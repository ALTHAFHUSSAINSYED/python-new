'''
CONCEPT: Creating Lists in Python
==================================
ANALOGY: Think of a list like a shopping cart - you can put different items in it:
apples, 5 bottles, $20.50, True (you're done shopping). Lists hold mixed items!

Lists are:
- Mutable (can be changed after creation)
- Ordered (items maintain their position)
- Allow duplicates
- Can store different data types together
'''

# Write a Python program to create a list and print all its elements

# METHOD 1: Creating a predefined list (commented out)
'''
List = ["Althaf", 24, 2.34, True, False, "apple"]  # Mixed data types: str, int, float, bool
print(List)  # Print entire list

# METHOD 2: Creating a List with user input elements (strings only)
List = input("Enter the elements separated by space: ").split()
# input() takes string, .split() converts "apple banana orange" → ["apple", "banana", "orange"]
print(List)
'''

# METHOD 3: Creating a List with user input and limiting elements
elements = input("Enter exactly 3 elements separated by space: ").split()[:3]
# .split() creates list from space-separated input
# [:3] is list slicing - takes only first 3 elements (0, 1, 2 indices)
# Example: Input "apple banana orange mango" → only ["apple", "banana", "orange"] stored
print(elements)  # Display the 3-element list





