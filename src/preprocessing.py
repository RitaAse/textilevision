
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageOps


def load_image(image_path: str | Path) -> np.ndarray:
    """
    Load an image and convert it to an RGB NumPy array.
    """

    image_path = Path(image_path)

    if not image_path.is_file():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    with Image.open(image_path) as image:
        image = ImageOps.exif_transpose(image)
        image = image.convert("RGB")

        return np.array(image)


def resize_image(
    image: np.ndarray,
    max_dimension: int = 800
) -> np.ndarray:
    """
    Resize an image while preserving its aspect ratio.
    Images smaller than the maximum dimension are unchanged.
    """

    if max_dimension <= 0:
        raise ValueError("max_dimension must be positive.")

    height, width = image.shape[:2]

    largest_dimension = max(height, width)

    if largest_dimension <= max_dimension:
        return image.copy()

    scale = max_dimension / largest_dimension

    new_width = max(1, round(width * scale))
    new_height = max(1, round(height * scale))

    resized_image = cv2.resize(
        image,
        (new_width, new_height),
        interpolation=cv2.INTER_AREA
    )

    return resized_image


def convert_to_lab(image: np.ndarray) -> np.ndarray:
    """
    Convert an RGB image into CIELAB colour space.

    Normalise RGB values before conversion to obtain
    conventional floating-point CIELAB values.
    """

    normalised_image = image.astype(np.float32) / 255.0

    lab_image = cv2.cvtColor(
        normalised_image,
        cv2.COLOR_RGB2LAB
    )

    return lab_image


def get_pixel_data(image: np.ndarray) -> np.ndarray:
    """
    Reshape a three-channel image into a two-dimensional
    array where each row represents a single pixel.
    """

    if image.ndim != 3 or image.shape[2] != 3:
        raise ValueError(
            "Expected an image with three colour channels."
        )

    return image.reshape(-1, 3)


def preprocess_image(
    image_path: str | Path,
    max_dimension: int = 800
) -> dict:
    """
    Execute the image preprocessing pipeline.
    """

    original_image = load_image(image_path)

    resized_image = resize_image(
        original_image,
        max_dimension
    )

    lab_image = convert_to_lab(resized_image)

    pixels = get_pixel_data(lab_image)

    return {
        "original_image": original_image,
        "resized_image": resized_image,
        "lab_image": lab_image,
        "pixels": pixels
    }
