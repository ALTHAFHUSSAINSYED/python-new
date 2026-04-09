'''
CONCEPT: Iterating Over Lists using Loops
==========================================
ANALOGY: Think of iteration as walking through a museum - you stop at each exhibit
(element) one by one. A for loop lets you visit each item in the list automatically.

This program shows different ways to collect and iterate through user input.
'''

# Write a Python program to iterate over a list using a loop.

# APPROACH 1: Iterate predefined list (commented)
'''
List = ["Althaf",24,2.34,True,False,"apple"]  # Mixed-type list
for item in List :  # Loop through each element
    print(item)  # Display each element one by one


# Write a Python program to iterate over a list using a loop by using user input.
user_input = int(input("Enter the elements = "))  # Get number of elements
List = []  # Empty list
for item in range (user_input) :  # Loop specified number of times
    element = input("Enter the elements = ")  # Get each element
    List.append(element)  # Add to list
print(List)  # Display complete list

'''

# APPROACH 2: Collect user input with automatic type conversion
def convert_value(value):  # Helper function to convert strings to proper types
    """Convert input to int, float, or bool if possible."""
    if value.lower() == "true":  # Check for boolean "true"
        return True
    elif value.lower() == "false":  # Check for boolean "false"
        return False
    try:
        if "." in value:  # Check if value contains decimal point
            return float(value)  # Convert to float (e.g., "3.14" → 3.14)
        return int(value)  # Try integer conversion (e.g., "42" → 42)
    except ValueError:  # If conversion fails
        return value  # Keep as string (e.g., "apple" → "apple")

user_input = int(input("Enter the limit = "))  # Get number of elements to collect
List = []  # Initialize empty list

for i in range(user_input):  # Loop specified number of times
    element = input("Enter the element: ")  # Get element from user
    List.append(convert_value(element))  # Convert to appropriate type and add to list
    # Example: "42" → 42 (int), "3.14" → 3.14 (float), "true" → True (bool)

print(List)  # Display final list with converted types
