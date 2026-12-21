
from pathlib import Path
from PIL import Image, ImageDraw


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SAMPLE_DIR = PROJECT_ROOT / "data" / "samples"


def generate_textile_sample(
    width: int = 800,
    height: int = 800,
    tile_size: int = 100
) -> Path:
    """
    Generate a synthetic repeating textile pattern
    using a predefined colour palette.
    """

    palette = {
        "teal": "#1D5558",
        "mustard": "#D5A637",
        "terracotta": "#A8573D",
        "cream": "#EBDFC1",
        "navy": "#233A49"
    }

    image = Image.new(
        "RGB",
        (width, height),
        palette["teal"]
    )

    draw = ImageDraw.Draw(image)

    for y in range(0, height, tile_size):
        for x in range(0, width, tile_size):

            center_x = x + tile_size // 2
            center_y = y + tile_size // 2

            # Draw the outer diamond
            draw.polygon(
                [
                    (center_x, y),
                    (x + tile_size, center_y),
                    (center_x, y + tile_size),
                    (x, center_y)
                ],
                fill=palette["mustard"]
            )

            # Draw the inner diamond
            offset = tile_size // 4

            draw.polygon(
                [
                    (center_x, y + offset),
                    (x + tile_size - offset, center_y),
                    (center_x, y + tile_size - offset),
                    (x + offset, center_y)
                ],
                fill=palette["terracotta"]
            )

            # Draw the central circle
            radius = tile_size // 8

            draw.ellipse(
                [
                    center_x - radius,
                    center_y - radius,
                    center_x + radius,
                    center_y + radius
                ],
                fill=palette["cream"]
            )

            # Draw decorative dots
            draw.ellipse(
                [x + 5, y + 5, x + 17, y + 17],
                fill=palette["navy"]
            )

    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)

    output_path = SAMPLE_DIR / "synthetic_textile_01.png"

    image.save(output_path)

    return output_path


if __name__ == "__main__":
    output = generate_textile_sample()
    print(f"Sample image created: {output}")
