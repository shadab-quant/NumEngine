def absolute_error(true_value, approximate_value):
    error = abs(true_value - approximate_value)

    return error

def relative_error(true_value, approximate_value):
    error = absolute_error(true_value, approximate_value)

    rel_error = error / abs(true_value)
    return rel_error

true_value = 100
approximate_value = 99

abs_error = absolute_error(true_value, approximate_value)
rel_error = relative_error(true_value, approximate_value)

print("Absolute Error:", abs_error)
print("Relative Error:", rel_error)
print("Percentage Error:", rel_error * 100, "%")