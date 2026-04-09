'''
CONCEPT: Positive or Negative Number Checker
=============================================
ANALOGY: Think of a thermometer - numbers above 0 are "hot" (positive),
numbers below 0 are "cold" (negative), and 0 is neutral.

This is a basic conditional program to check if a number is positive or negative.
Note: This program has a small bug - it classifies 0 as "positive" when it's actually neither!
'''

a = int(input("Enter the number = "))  # Take user input and convert to integer

if a < 0:  # Check if number is less than 0
    print("a is a negative number")  # Number is below zero (e.g., -5, -100)
else:  # If number is >= 0 (includes 0 and all positive numbers)
    print("a is a positive number")  # Number is 0 or above (e.g., 0, 5, 100)

# BUG NOTICE: This code treats 0 as positive, which is technically incorrect!
# CORRECTED VERSION:
# if a < 0:
#     print("a is a negative number")
# elif a > 0:
#     print("a is a positive number")
# else:  # a == 0
#     print("a is zero (neither positive nor negative)")