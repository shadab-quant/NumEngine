from numengine import absolute_error, relative_error

a = 1000000.123456
b = 1000000.123455

result = a - b
expected = 0.000001

print("Result:", result)
print("Expected:", expected)

print("Absolute error:", absolute_error(expected, result))
print("Relative error:", relative_error(expected, result))