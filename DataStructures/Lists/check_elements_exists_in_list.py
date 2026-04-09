'''
CONCEPT: Checking Element Existence in List
============================================
ANALOGY: Think of this like checking if a specific book is on your bookshelf.
You look through each shelf (element) and say "yes, found it!" or "nope, not here."

The 'in' operator in Python checks if an element exists in a collection.
Returns True if found, False if not found.
'''

# Write a Python program to check if an element exists in a list
List = ["Althaf", 2, 3.14, 74/2, True, []]  # Predefined list with mixed types

def converted_values(value):  # Helper function to convert user input to appropriate type
    if value.lower() == "true":  # Check for boolean True (case-insensitive)
        return True
    elif value.lower() == "false":  # Check for boolean False
        return False
    try:
        if "." in value:  # Check if it's a float
            return float(value)  # Convert to float (e.g., "3.14" → 3.14)
        else:
            return int(value)  # Convert to integer (e.g., "5" → 5)
    except ValueError:  # If conversion fails
        return value  # Keep as string

user_input = converted_values(input("Enter the elements to check the List for the elements = "))
# Get user input and convert to appropriate type

if user_input in List:  # Check if user_input exists in List (searches entire list)
    # 'in' operator returns True if element found, False if not
    print(user_input, "element is there in the List")  # Element found
else:
    print(user_input, "element is not there in the List")  # Element not found

# Example: If List = [1, 2, 3] and user_input = 2 → "2 element is there in the List"
# Example: If List = [1, 2, 3] and user_input = 5 → "5 element is not there in the List"
