'''
CONCEPT: List Concatenation - Combining Two Lists
==================================================
ANALOGY: Think of concatenation like merging two train cars into one long train.
Train 1: [car1, car2, car3] + Train 2: [car4, car5] = Long train: [car1, car2, car3, car4, car5]

This program demonstrates:
1. Simple list concatenation using + operator
2. Creating and concatenating user input lists with automatic type conversion
'''

# Write a Python program to concatenate two lists

# EXAMPLE 1: Simple concatenation
List = ["Althaf", 3, 2.5, True, False, "Karthik"]  # First list (6 elements)
List2 = ["RAGHU", 34, 2.56, [], {}, "Maker"]  # Second list (6 elements)
print(List + List2)  # Concatenate using + operator → combines into 12-element list
# Output: ["Althaf", 3, 2.5, True, False, "Karthik", "RAGHU", 34, 2.56, [], {}, "Maker"]

# EXAMPLE 2: Concatenate two user input lists with type conversion
def converted_values(value):  # Helper function to convert string input to appropriate type
    if value.lower() == "true":  # Check for boolean True
        return True
    elif value.lower() == "false":  # Check for boolean False
        return False
    
    try:
        if "." in value:  # Check if it's a float (has decimal point)
            return float(value)  # Convert to float
        else:
            return int(value)  # Convert to integer
    
    except ValueError:  # If conversion fails
        return value  # Keep as string

user_input = int(input("Enter the Limit of Elements = "))  # Get size of first list
user_input2 = int(input("Enter the Limit of Elements = "))  # Get size of second list

List = []  # Initialize first empty list
List2 = []  # Initialize second empty list

for item in range(user_input):  # Loop to fill first list
    elements = input("Enter the Elements = ")  # Get element
    List.append(converted_values(elements))  # Convert type and add to List
print(List)  # Display first list

for item in range(user_input2):  # Loop to fill second list
    elements = input("Enter the Elements = ")  # Get element
    List2.append(converted_values(elements))  # Convert type and add to List2
print(List2)  # Display second list
print()  # Print empty line for formatting
print(List + List2)  # Concatenate and display combined list