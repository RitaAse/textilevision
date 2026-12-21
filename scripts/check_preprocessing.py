
import numpy as np

from src.preprocessing import preprocess_image


IMAGE_PATH = "data/samples/synthetic_textile_01.png"

result = preprocess_image(IMAGE_PATH)

original = result["original_image"]
resized = result["resized_image"]
lab = result["lab_image"]
pixels = result["pixels"]

print("IMAGE PREPROCESSING RESULTS")
print("-" * 40)

print(f"Original image shape: {original.shape}")
print(f"Resized image shape: {resized.shape}")
print(f"LAB image shape: {lab.shape}")
print(f"Pixel dataset shape: {pixels.shape}")

print(f"Original data type: {original.dtype}")
print(f"LAB data type: {lab.dtype}")

print("\nFirst five LAB pixels:")
print(pixels[:5])

unique_colours = np.unique(
    original.reshape(-1, 3),
    axis=0
)

print(f"\nUnique RGB colours: {len(unique_colours)}")

print("\nPreprocessing completed successfully.")
