'''
CONCEPT: Finding Largest Element in List
=========================================
ANALOGY: Like finding the tallest person in a classroom - you look at everyone's height
and identify the maximum.

Python's max() function automatically finds the largest value in a collection.
'''

# Write a Python program to find the largest element in a list

# SIMPLE APPROACH (commented):
'''
List = list(map(int, input("Enter the Elements =").split()))  # Get integers from user
print(max(List))  # max() returns largest value
'''

def max_number_list(num):  # Function to find maximum number
    list(num)  # Convert to list (redundant if already a list)
    return max(num)  # Return largest value using max()

user_input = list(map(int, input("Enter the Elements =").split()))  # Get space-separated integers
# Example: "5 10 3 8 15" → [5, 10, 3, 8, 15]
# map(int, ...) converts each string to integer

print(max_number_list(user_input))  # Display largest number (15 in example above)