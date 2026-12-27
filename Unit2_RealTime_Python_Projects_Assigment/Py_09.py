# Image Pixel Transformer (Grayscale and Threshold)

from functools import reduce

# Each pixel is represented as an (R, G, B) tuple.
pixels = [
    (255, 0, 0), (0, 255, 0), (0, 0, 255), (30, 30, 30),
    (200, 200, 200), (100, 120, 140), (15, 15, 15), (240, 240, 240)
]

# Luminance formula converts each RGB tuple into a grayscale brightness value.
grayscale = list(map(
    lambda pixel: round(0.299 * pixel[0] + 0.587 * pixel[1] + 0.114 * pixel[2]),
    pixels
))

threshold = int(input("Enter grayscale threshold (0-255): "))
dark_pixels = list(filter(lambda brightness: brightness < threshold, grayscale))
average_brightness = reduce(lambda total, value: total + value, grayscale, 0) / len(grayscale)
binary_pixels = list(map(lambda value: 0 if value < threshold else 255, grayscale))

print("\nGrayscale values:")
print(grayscale)
print("Dark pixel count:", len(dark_pixels))
print("Average brightness:", round(average_brightness, 2))

print("\nGrayscale ASCII representation")
for index, value in enumerate(grayscale):
    print("#" if value < 85 else "+" if value < 170 else ".", end=" ")
    if (index + 1) % 4 == 0:
        print()

print("\nBinary (black/white) ASCII representation")
for index, value in enumerate(binary_pixels):
    print(" " if value == 0 else "#", end=" ")
    if (index + 1) % 4 == 0:
        print()
