
import cv2
import numpy as np

from sklearn.cluster import KMeans

from src.preprocessing import preprocess_image


def rgb_to_hex(rgb: np.ndarray) -> str:
    """
    Convert RGB colour values into a HEX colour code.
    """

    red, green, blue = map(int, rgb)

    return f"#{red:02X}{green:02X}{blue:02X}"


def lab_to_rgb(lab_colours: np.ndarray) -> np.ndarray:
    """
    Convert CIELAB colour values into RGB values
    suitable for visualisation and image reconstruction.
    """

    lab_colours = np.asarray(
        lab_colours,
        dtype=np.float32
    ).reshape(1, -1, 3)

    rgb_colours = cv2.cvtColor(
        lab_colours,
        cv2.COLOR_LAB2RGB
    )

    rgb_colours = np.clip(
        np.rint(rgb_colours * 255),
        0,
        255
    ).astype(np.uint8)

    return rgb_colours.reshape(-1, 3)


def extract_dominant_colours(
    pixels: np.ndarray,
    n_colours: int = 5,
    sample_size: int = 50000,
    random_state: int = 42
) -> dict:
    """
    Extract dominant colours using K-Means clustering
    in CIELAB colour space.
    """

    if pixels.ndim != 2 or pixels.shape[1] != 3:
        raise ValueError(
            "Expected pixel data with three colour features."
        )

    if len(pixels) == 0:
        raise ValueError("Pixel data cannot be empty.")

    if n_colours < 1:
        raise ValueError(
            "Number of colours must be at least one."
        )

    if sample_size < 1:
        raise ValueError(
            "Sample size must be at least one."
        )

    if not np.isfinite(pixels).all():
        raise ValueError(
            "Pixel data contains invalid numerical values."
        )

    # Sample pixels to reduce computational cost
    rng = np.random.default_rng(random_state)

    if len(pixels) > sample_size:

        sample_indices = rng.choice(
            len(pixels),
            size=sample_size,
            replace=False
        )

        training_pixels = pixels[sample_indices]

    else:
        training_pixels = pixels

    # Check that sufficient distinct colours exist
    unique_training_colours = np.unique(
        training_pixels,
        axis=0
    )

    effective_n_colours = min(
        n_colours,
        len(unique_training_colours)
    )

    # Initialise the clustering model
    model = KMeans(
        n_clusters=effective_n_colours,
        init="k-means++",
        n_init=10,
        random_state=random_state
    )

    # Train using the sampled pixels
    model.fit(training_pixels)

    # Assign every pixel to its nearest cluster
    labels = model.predict(pixels)

    # Extract the representative CIELAB colours
    lab_centres = model.cluster_centers_

    # Convert the representative colours to RGB
    rgb_centres = lab_to_rgb(lab_centres)

    # Calculate the number of pixels per colour
    counts = np.bincount(
        labels,
        minlength=effective_n_colours
    )

    proportions = counts / len(labels)

    # Sort colours from most to least dominant
    sorted_indices = np.argsort(-counts)

    palette = []

    for rank, cluster_id in enumerate(sorted_indices, start=1):

        rgb = rgb_centres[cluster_id]

        palette.append({
            "rank": rank,
            "cluster_id": int(cluster_id),
            "hex": rgb_to_hex(rgb),
            "rgb": rgb.tolist(),
            "lab": lab_centres[cluster_id].tolist(),
            "pixel_count": int(counts[cluster_id]),
            "percentage": float(
                proportions[cluster_id] * 100
            )
        })

    return {
        "palette": palette,
        "labels": labels,
        "lab_centres": lab_centres,
        "rgb_centres": rgb_centres,
        "training_pixel_count": len(training_pixels),
        "total_pixel_count": len(pixels),
        "requested_colours": n_colours,
        "effective_colours": effective_n_colours,
        "inertia": float(model.inertia_),
        "iterations": int(model.n_iter_)
    }


def analyse_image_colours(
    image_path: str,
    n_colours: int = 5,
    max_dimension: int = 800,
    sample_size: int = 50000
) -> dict:
    """
    Execute the complete image colour analysis pipeline.
    """

    preprocessed = preprocess_image(
        image_path,
        max_dimension=max_dimension
    )

    extraction = extract_dominant_colours(
        preprocessed["pixels"],
        n_colours=n_colours,
        sample_size=sample_size
    )

    # Reconstruct the image using the cluster colours
    height, width = preprocessed["resized_image"].shape[:2]

    quantized_image = extraction["rgb_centres"][
        extraction["labels"]
    ].reshape(height, width, 3)

    return {
        **preprocessed,
        **extraction,
        "quantized_image": quantized_image
    }
