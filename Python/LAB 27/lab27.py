import numpy as np

print("==========================================")
print("     DATA ANALYSIS & VARIATION TOOL")
print("==========================================")

n = int(input("\nHow many values do you want to analyze? "))

vals = []
for i in range(n):
    v = float(input("Enter value " + str(i + 1) + ": "))
    vals.append(v)

data = np.array(vals)

total = np.sum(data)
mean = np.mean(data)
minimum = np.min(data)
maximum = np.max(data)

print("\n--- Dataset Summary ---")
print("Values Entered  :", data)
print("Total Count     :", len(data))
print("Sum             :", "{:.2f}".format(total))
print("Mean (Average)  :", "{:.2f}".format(mean))
print("Minimum         :", "{:.2f}".format(minimum))
print("Maximum         :", "{:.2f}".format(maximum))

var = np.var(data)
std = np.std(data)

print("\n--- Spread & Variation Measures ---")
print("Variance (var)      :", "{:.2f}".format(var))
print("Std Deviation (std) :", "{:.2f}".format(std))

if std < 10:
    print("Spread Insight      : Low variation (values stay close to the mean).")
else:
    print("Spread Insight      : High variation (values are widely spread out).")

above = data[data > mean]

print("\n--- Values Above Mean ---")
print("Above-Mean Values :", above)
print("Count Above Mean  :", len(above))
print("==========================================")