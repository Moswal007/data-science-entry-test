def string_reverse(s):
    """
    Task 1
    - Reverse a given string.
    - s must be a string.
    - Return the reversed string.
    """

    # Check if input is a string
    if not isinstance(s, str):
        return -1  # Return -1 if input is not a string

    # Reverse the string using slicing
    reversed_string = s[::-1]

    # Return the reversed string
    return reversed_string


# Task 2: Invoke the function with given scenarios

# Scenario 1
result1 = string_reverse("Hello World")
print("Result 1:", result1)  # Expected: "dlroW olleH"

print("----------------------")

# Scenario 2
result2 = string_reverse("Python")
print("Result 2:", result2)  # Expected: "nohtyP"