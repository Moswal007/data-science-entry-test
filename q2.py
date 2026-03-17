def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Search for all occurrences of find_val in lst and replace them with replace_val.
    - lst must be a list.
    - Return the modified list.
    """

    # Check if input is a list
    if not isinstance(lst, list):
        return -1  # Return -1 if lst is not a list

    # Loop through the list using index
    for i in range(len(lst)):
        # If element matches find_val, replace it
        if lst[i] == find_val:
            lst[i] = replace_val

    # Return the modified list
    return lst


# Task 2: Invoke the function with given scenarios

# Scenario 1
result1 = find_and_replace([1, 2, 3, 4, 2, 2], 2, 5)
print("Result 1:", result1)  # Expected: [1, 5, 3, 4, 5, 5]

print("----------------------")

# Scenario 2
result2 = find_and_replace(["apple", "banana", "apple"], "apple", "orange")
print("Result 2:", result2)  # Expected: ["orange", "banana", "orange"]