a = 0.1
b = 0.2

result = a + b

print("Result:", result)
print("Difference:", result - 0.3)
print("Rounded result:", round(result, 2))

tolerance = 1e-10

if abs(result - 0.3) < tolerance:
    print("Approximately equal")
else:
    print("Not equal")

a = 1.0
b = 1e-16

print(a + b == 1.0)

import numpy as np

epsilon = np.finfo(float).eps

print("Machine epsilon:", epsilon)

print(1.0 + epsilon)
print(1.0 + epsilon / 2)
print(1.0 + epsilon * 2)