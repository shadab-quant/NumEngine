import math1
x = 1e16

# Direct formula
direct = math.sqrt(x + 1) - math.sqrt(x)

# Stable formula
stable = 1 / (math.sqrt(x + 1) + math.sqrt(x))

print("Direct result:", direct)
print("Stable result:", stable)