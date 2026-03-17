def update_dictionary(dct, key, value):
    """
    Task 1
    - Update dictionary with a new key-value pair.
    - If key exists, print original value, then update it.
    - Return the updated dictionary.
    """

    # Check if input is a dictionary
    if not isinstance(dct, dict):
        return -1  # Return -1 if input is not a dictionary

    # Check if the key already exists
    if key in dct:
        print("Original value:", dct[key])  # Print old value

    # Update or add the key-value pair
    dct[key] = value

    # Return updated dictionary
    return dct


# Task 2: Invoke the function with given scenarios

# Scenario 1: Empty dictionary
result1 = update_dictionary({}, "name", "Alice")
print("Result 1:", result1)  # Expected: {"name": "Alice"}

print("----------------------")

# Scenario 2: Key already exists
result2 = update_dictionary({"age": 25}, "age", 26)
print("Result 2:", result2)  # Expected: {"age": 26}