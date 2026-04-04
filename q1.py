def swap(x, y):
    """
    Task 1
    - Swap the values of x and y using only x and y variables.
    - x and y must be numeric (int or float).
    - Return -1 if either x or y is not numeric.
    - Print the swapped values if both are numeric.
    """

    # Check if both x and y are numeric (int or float)
    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        return -1

    # Swap values using a temporary approach (without extra variables)
    # Python allows tuple unpacking for swapping
    x, y = y, x

    # Print swapped values
    print("Swapped values:")
    print("x =", x)
    print("y =", y)
#  try changing Q1

# Task 2: Invoke the function with given scenarios

# Scenario 1: Non-numeric input
result1 = swap("Apple", 10)
print("Result:", result1)  # Expected output: -1

print("----------------------")

# Scenario 2: Numeric input
result2 = swap(9, 17)
print("Result:", result2)  # Expected output: None (since function prints values)