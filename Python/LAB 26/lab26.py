import numpy as np

print("==========================================")
print("        IMAGE DATA PROCESSING TOOL")
print("==========================================")

print("\n--- 1. Original 4x4 Pixel Grid ---")
arr = np.arange(10, 161, 10)
grid = arr.reshape(4, 4)

print(grid)
print("Shape      :", grid.shape)
print("Dimensions :", grid.ndim)

print("\n--- 2. Pixel Indexing ---")
print("Top-left pixel  [0, 0]  :", grid[0, 0])
print("Bottom-right    [-1, -1]:", grid[-1, -1])

r = int(input("Enter row index (0-3) to inspect    : "))
c = int(input("Enter column index (0-3) to inspect : "))

if 0 <= r <= 3 and 0 <= c <= 3:
    print("Pixel at (" + str(r) + ", " + str(c) + ") =", grid[r, c])
else:
    print("[ERROR] Index out of bounds! Enter values between 0 and 3.")

print("\n--- 3. Slicing & Cropping ---")
col = int(input("Enter column index (0-3) to extract full column: "))

if 0 <= col <= 3:
    print("Column", col, "pixels:", grid[:, col])
else:
    print("[ERROR] Column index out of bounds!")

crop = grid[:2, :2].copy()
print("\nCropped Top-Left 2x2 Region:")
print(crop)

val = int(input("Enter brightness value to add to cropped patch (e.g., 15): "))
bright = crop + val

print("\nBrightened Crop:")
print(bright)
print("Original Image Top-Left [0, 0] Still Unchanged:", grid[0, 0])

print("\n--- 4. Reshaping & Orientation ---")
print("Reshaped (2x8):")
print(grid.reshape(2, 8))

print("\nTransposed (.T):")
print(grid.T)

flat = grid.flatten()
print("\nFlattened Back to 1D:", flat)
print("Flattened Shape     :", flat.shape)
print("==========================================")