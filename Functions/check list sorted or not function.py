'''
CONCEPT: Checking if List is Sorted
====================================
ANALOGY: Think of checking if books on a shelf are arranged in order - you compare the
current arrangement with what it SHOULD look like if sorted. If they match, it's sorted!

This uses Python's sorted() function to compare original vs sorted version.
'''

# Write a Python function to check if a list is sorted.

def list_sorted_or_not(List):  # Function to check if list is already sorted
    if List == sorted(List):  # Compare original list with sorted version
        # sorted(List) creates a NEW sorted list without modifying original
        # If they're equal, the list was already sorted!
        # Example: [1,2,3] == sorted([1,2,3]) → [1,2,3] == [1,2,3] → True
        # Example: [3,1,2] == sorted([3,1,2]) → [3,1,2] == [1,2,3] → False
        return True  # List is sorted
    else:
        return False  # List is not sorted

def convert_values(value):  # Helper function to convert strings to proper types
    try:
        if "." in value:  # Check for decimal point
            return float(value)  # Convert to float (e.g., "3.14" → 3.14)
        return int(value)  # Convert to integer (e.g., "42" → 42)
    except ValueError :  # If conversion fails
        return value  # Keep as string (e.g., "apple" → "apple")

user_input = list(input("Enter the elements = ").split())  # Get space-separated elements
# Example: "1 5 3 8" → ["1", "5", "3", "8"]

user_input = [convert_values(i) for i in user_input]  # Convert to proper types
# ["1", "5", "3", "8"] → [1, 5, 3, 8]

print(list_sorted_or_not(user_input))  # Check and display result
# Example: [1, 5, 3, 8] → False (not sorted)
# Example: [1, 3, 5, 8] → True (sorted!)
