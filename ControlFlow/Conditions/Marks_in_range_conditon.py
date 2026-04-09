'''
CONCEPT: Range Validation for Marks
====================================
ANALOGY: Think of this like checking if a score is valid on a test. Tests usually have
a maximum score (like 100 points) and minimum score (0 points). Any score outside this
range is invalid - like scoring 150 points or -20 points, which is impossible!

This program validates if entered marks fall within the acceptable range of 0-100.
Uses AND operator to check both lower and upper bounds.
'''

# Check whether the given marks are within the range or not from 0-100
marks = int(input("Enter the marks = "))  # Take marks input and convert to integer

if marks >= 0 and marks <= 100:  # Check if marks are between 0 and 100 (inclusive)
    # Can also be written as: if 0 <= marks <= 100:  (Python's chained comparison)
    print("Marks are in Range")  # Marks are valid (0-100)
else:  # If marks < 0 OR marks > 100
    print("Marks are not in Range")  # Marks are invalid (negative or more than 100)
