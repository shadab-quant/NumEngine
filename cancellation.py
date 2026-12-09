a = 1000000.123456
b = 1000000.123455

result = a - b

print("Result:", result)
print("Expected:", 0.000001)

print("Absolute error:", abs(result - 0.000001))
print("Relative error:", abs(result - 0.000001) / 0.000001)