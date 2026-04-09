'''
CONCEPT: Finding Maximum and Minimum Elements in List
======================================================
ANALOGY: Think of max() as finding the tallest person in a group and min() as finding
the shortest person. Python's built-in functions automatically scan through the list
and identify the extreme values.
'''

# Write a Python program to find the maximum and minimum elements in a list.

List = [2, 23, 1, 22, 3.14, 78, 89.0, 34.2]  # Mixed list of integers and floats

print(max(List))  # max() finds largest value: 89.0
# Scans through all elements and returns the highest number

print(min(List))  # min() finds smallest value: 1
# Scans through all elements and returns the lowest number

