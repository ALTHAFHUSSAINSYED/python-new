'''
CONCEPT: Finding Minimum and Maximum Values in List
====================================================
ANALOGY: Think of finding min/max like finding the shortest and tallest person in a group.
You look at everyone and identify who's smallest and who's biggest.

Python's built-in functions:
- min(List) → Returns smallest value
- max(List) → Returns largest value
'''

# Write a Python function to find the minimum and maximum values in a list

def min_and_max_value(List):  # Function to find min and max
    print(f"The minimum value of a List is =", min(List))  # min() finds smallest value
    print(f"The maximum value of a List is =", max(List))  # max() finds largest value

user_input = input("Enter the Numbers = ").split()  # Get space-separated numbers as list of strings
# Example: "5 10 3 8" → ["5", "10", "3", "8"]

user_input = [int(x) for x in user_input]  # List comprehension: convert each string to integer
# ["5", "10", "3", "8"] → [5, 10, 3, 8]

min_and_max_value(user_input)  # Call function with converted integer list
# Output: min = 3, max = 10