def check_divisibility(num, divisor):
    """
    Task 1
    - Check if num is divisible by divisor.
    - Both must be numeric.
    - Return True if divisible, else False.
    """

    # Check if both inputs are numeric (int or float)
    if not isinstance(num, (int, float)) or not isinstance(divisor, (int, float)):
        return -1  # Return -1 if inputs are not numeric

    # Check division by zero (important edge case)
    if divisor == 0:
        return -1  # Cannot divide by zero

    # Check divisibility using modulus operator
    if num % divisor == 0:
        return True
    else:
        return False


# Task 2: Invoke the function with given scenarios

# Scenario 1
result1 = check_divisibility(10, 2)
print("Result 1:", result1)  # Expected: True

print("----------------------")

# Scenario 2
result2 = check_divisibility(7, 3)
print("Result 2:", result2)  # Expected: False