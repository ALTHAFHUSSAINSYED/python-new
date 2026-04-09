'''
CONCEPT: List Indexing and Accessing Elements
==============================================
ANALOGY: Think of a list like apartment numbers. Apartment #0 is the first one,
#1 is the second, and so on. You can visit any apartment by its number (index).

Indexing in Python:
- Positive indexing: 0, 1, 2, 3... (starts from beginning)
- Negative indexing: -1, -2, -3... (starts from end, -1 is last element)
'''

# Write a Python program to access list elements using indexing
List = ["Althaf", 24, 2.34, True, False, "apple"]  # Create list with 6 elements (indices 0-5)

i = int(input("Enter the Index to access elements in the List = "))  # Take index input from user
print(List[i])  # Access and print element at index i
# Example: If i=0 → prints "Althaf", if i=5 → prints "apple"
# Note: If i >= 6 or i < -6, will cause IndexError (index out of range)

List.reverse()  # Reverse the list in-place (first becomes last, last becomes first)
# Before: ["Althaf", 24, 2.34, True, False, "apple"]
# After:  ["apple", False, True, 2.34, 24, "Althaf"]
print(List)  # Display reversed list