
from pathlib import Path
from time import perf_counter
import json

import numpy as np

from src.colour_extraction import (
    analyse_image_colours,
    rgb_to_hex
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]

IMAGE_PATH = (
    PROJECT_ROOT
    / "data"
    / "samples"
    / "synthetic_textile_01.png"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 1. Execute colour extraction

start_time = perf_counter()

result = analyse_image_colours(
    image_path=str(IMAGE_PATH),
    n_colours=5
)

processing_time = perf_counter() - start_time

original = result["original_image"]

reconstructed = result["quantized_image"]

palette = result["palette"]


# 2. Establish ground truth from the original image

unique_colours, counts = np.unique(
    original.reshape(-1, 3),
    axis=0,
    return_counts=True
)

total_pixels = original.shape[0] * original.shape[1]

ground_truth = {
    rgb_to_hex(colour): float(count / total_pixels * 100)
    for colour, count in zip(unique_colours, counts)
}

predicted_palette = {
    colour["hex"]: colour["percentage"]
    for colour in palette
}


# 3. Calculate palette recovery rate

matched_colours = (
    set(ground_truth)
    & set(predicted_palette)
)

palette_recovery_rate = (
    len(matched_colours)
    / len(ground_truth)
    * 100
)


# 4. Evaluate colour coverage

all_colours = (
    set(ground_truth)
    | set(predicted_palette)
)

coverage_errors = []

for colour in sorted(all_colours):

    actual = ground_truth.get(colour, 0.0)

    predicted = predicted_palette.get(colour, 0.0)

    error = abs(actual - predicted)

    coverage_errors.append({
        "hex": colour,
        "actual_coverage": actual,
        "predicted_coverage": predicted,
        "absolute_error_pp": error
    })

mean_coverage_error = float(np.mean([
    item["absolute_error_pp"]
    for item in coverage_errors
]))


# 5. Evaluate pixel reconstruction

if original.shape != reconstructed.shape:

    raise ValueError(
        "Pixel evaluation requires matching image dimensions."
    )

correct_pixels = np.all(
    original == reconstructed,
    axis=2
)

pixel_accuracy = float(
    np.mean(correct_pixels) * 100
)


# 6. Calculate reconstruction MAE

difference = np.abs(
    original.astype(np.float32)
    - reconstructed.astype(np.float32)
)

mae = float(np.mean(difference))


# 7. Check reproducibility

second_result = analyse_image_colours(
    image_path=str(IMAGE_PATH),
    n_colours=5
)

reproducible = bool(
    np.array_equal(
        reconstructed,
        second_result["quantized_image"]
    )
)


# 8. Compile evaluation results

metrics = {
    "image": IMAGE_PATH.name,
    "total_pixels": total_pixels,
    "original_colours": len(ground_truth),
    "extracted_colours": len(predicted_palette),
    "matched_colours": len(matched_colours),
    "palette_recovery_pct": palette_recovery_rate,
    "mean_coverage_error_pp": mean_coverage_error,
    "pixel_accuracy_pct": pixel_accuracy,
    "mean_absolute_error": mae,
    "processing_time_seconds": processing_time,
    "reproducible": reproducible
}


# 9. Display evaluation results

print("\nTEXTILEVISION - EVALUATION REPORT")
print("=" * 60)

print(f"Total pixels: {total_pixels:,}")
print(f"Original colours: {len(ground_truth)}")
print(f"Extracted colours: {len(predicted_palette)}")
print(f"Matched colours: {len(matched_colours)}")

print("\nPERFORMANCE METRICS")
print("-" * 60)

print(
    f"Palette recovery rate: "
    f"{palette_recovery_rate:.2f}%"
)

print(
    f"Mean coverage error: "
    f"{mean_coverage_error:.6f} percentage points"
)

print(
    f"Pixel reconstruction accuracy: "
    f"{pixel_accuracy:.4f}%"
)

print(f"Mean Absolute Error: {mae:.6f}")

print(f"Processing time: {processing_time:.3f} seconds")

print(f"Reproducible: {reproducible}")


print("\nCOLOUR COVERAGE VALIDATION")
print("-" * 60)

print(
    f"{'HEX':<12}"
    f"{'Actual':<12}"
    f"{'Predicted':<12}"
    f"{'Error (pp)'}"
)

for item in coverage_errors:

    print(
        f"{item['hex']:<12}"
        f"{item['actual_coverage']:<12.4f}"
        f"{item['predicted_coverage']:<12.4f}"
        f"{item['absolute_error_pp']:.6f}"
    )


# 10. Export evaluation results

evaluation_path = OUTPUT_DIR / "evaluation_results.json"

with evaluation_path.open("w", encoding="utf-8") as file:

    json.dump(
        {
            "metrics": metrics,
            "coverage_validation": coverage_errors
        },
        file,
        indent=4
    )

print(f"\nEvaluation report saved: {evaluation_path}")
