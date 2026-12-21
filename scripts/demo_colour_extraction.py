
from pathlib import Path
from time import perf_counter
import json

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from src.colour_extraction import analyse_image_colours


PROJECT_ROOT = Path(__file__).resolve().parents[1]

IMAGE_PATH = (
    PROJECT_ROOT
    / "data"
    / "samples"
    / "synthetic_textile_01.png"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# Measure colour analysis processing time
start_time = perf_counter()

result = analyse_image_colours(
    image_path=str(IMAGE_PATH),
    n_colours=5
)

elapsed_time = perf_counter() - start_time

palette = result["palette"]


# Display numerical results
print("\nTEXTILEVISION - COLOUR ANALYSIS")
print("=" * 65)

print(f"Training pixels: {result['training_pixel_count']:,}")
print(f"Total analysed pixels: {result['total_pixel_count']:,}")
print(f"Requested colours: {result['requested_colours']}")
print(f"Extracted colours: {result['effective_colours']}")
print(f"K-Means iterations: {result['iterations']}")
print(f"Processing time: {elapsed_time:.3f} seconds")

print("\nDOMINANT COLOUR PALETTE")
print("-" * 65)

print(
    f"{'Rank':<6}"
    f"{'HEX':<12}"
    f"{'RGB':<20}"
    f"{'Pixels':<12}"
    f"{'Coverage'}"
)

print("-" * 65)

for colour in palette:

    print(
        f"{colour['rank']:<6}"
        f"{colour['hex']:<12}"
        f"{str(colour['rgb']):<20}"
        f"{colour['pixel_count']:<12,}"
        f"{colour['percentage']:.2f}%"
    )

total_coverage = sum(
    colour["percentage"] for colour in palette
)

print("-" * 65)
print(f"Total colour coverage: {total_coverage:.2f}%")


# Create the visual colour analysis report
fig, axes = plt.subplots(
    1,
    3,
    figsize=(15, 5),
    gridspec_kw={"width_ratios": [1, 1, 1.15]}
)

# Original image
axes[0].imshow(result["original_image"])
axes[0].set_title("Original Textile")
axes[0].axis("off")

# Quantized image
axes[1].imshow(result["quantized_image"])
axes[1].set_title("Colour Quantization")
axes[1].axis("off")

# Extracted colour palette
palette_axis = axes[2]

palette_axis.set_xlim(0, 1)
palette_axis.set_ylim(0, len(palette))
palette_axis.set_title("Extracted Colour Palette")
palette_axis.axis("off")

for index, colour in enumerate(palette):

    y_position = len(palette) - index - 1

    palette_axis.add_patch(
        Rectangle(
            (0.02, y_position + 0.1),
            0.35,
            0.8,
            facecolor=colour["hex"]
        )
    )

    palette_axis.text(
        0.42,
        y_position + 0.62,
        colour["hex"],
        fontsize=11,
        fontweight="bold"
    )

    palette_axis.text(
        0.42,
        y_position + 0.28,
        f"{colour['percentage']:.2f}% coverage",
        fontsize=10
    )

fig.suptitle(
    "TextileVision | Automated Colour Analysis",
    fontsize=17,
    fontweight="bold"
)

plt.tight_layout()

report_path = OUTPUT_DIR / "colour_analysis_report.png"

plt.savefig(
    report_path,
    dpi=200,
    bbox_inches="tight"
)


# Export the extracted palette as JSON
palette_path = OUTPUT_DIR / "extracted_palette.json"

with palette_path.open("w", encoding="utf-8") as file:

    json.dump(
        palette,
        file,
        indent=4
    )


print(f"\nVisual report saved: {report_path}")
print(f"Colour palette saved: {palette_path}")

plt.show()
