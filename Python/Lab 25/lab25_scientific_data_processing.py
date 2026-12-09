import numpy as np

print("SCIENTIFIC DATA PROCESSING TOOL")
n = int(input("How many readings do you want to enter? "))
readings = []
for i in range(1, n + 1):
    value = float(input(f"Enter reading {i}: "))
    readings.append(value)

data = np.array(readings)
baseline = np.zeros(n)

print("Array Details")
print("Original Readings :", data)
print("Dimensions (ndim) :", data.ndim)
print("Shape             :", data.shape)
print("Total Items (size):", data.size)
print("Data Type (dtype) :", data.dtype)
print("Baseline (Zeros)  :", baseline)

print("Adjust Readings")
offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

added = data + offset
scaled = data * factor

print("Adjusted Arrays")
print(f"After adding {offset}     :", added)
print(f"After multiplying by {factor}:", scaled)
