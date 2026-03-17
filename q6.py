def find_first_negative(lst):
    """
    Task 1
    - Find the first negative number in a list using a while loop.
    - Return the first negative number if found.
    - Otherwise, return "No negatives".
    """

    # Check if input is a list
    if not isinstance(lst, list):
        return -1

    # Initialize index
    i = 0

    # Loop through the list using while
    while i < len(lst):
        # Check if current element is negative
        if isinstance(lst[i], (int, float)) and lst[i] < 0:
            return lst[i]  # Return first negative number
        i += 1  # Move to next index

    # If no negative number is found
    return "No negatives"


# Task 2: Invoke the function with given scenarios

# Scenario 1
result1 = find_first_negative([3, 5, -1, 7, -2, 8])
print("Result 1:", result1)  # Expected: -1

print("----------------------")

# Scenario 2
result2 = find_first_negative([2, 10, 7, 0])
print("Result 2:", result2)  # Expected: "No negatives"