'''
CONCEPT: Absolute Difference Calculator (Always Positive Result)
=================================================================
ANALOGY: Think of distance between two points on a number line. Distance is always positive!
If you're at point 5 and walk to point 2, the distance is 3 (not -3).
Similarly, 2 to 5 is also 3 (not negative).

This program finds the POSITIVE difference between two numbers by checking which is larger
and always subtracting smaller from larger.

Alternative: Python has built-in abs() function: abs(No_1 - No_2) does this automatically!
'''

# Find the positive (absolute) difference between two numbers based on condition
No_1 = int(input("Enter the number = "))  # Take first number input and convert to integer
No_2 = int(input("Enter the number = "))  # Take second number input and convert to integer

if No_1 - No_2 > 0:  # Check if (No_1 - No_2) is positive, meaning No_1 is larger
    print("The answer is = ", No_1 - No_2)  # Subtract smaller from larger: No_1 - No_2
else:  # If (No_1 - No_2) is 0 or negative, meaning No_2 is larger or equal
    print("The answer is = ", No_2 - No_1)  # Subtract smaller from larger: No_2 - No_1

# Example scenarios:
# No_1=10, No_2=3 → 10-3=7>0 → prints 7
# No_1=3, No_2=10 → 3-10=-7<0 → prints 10-3=7 (always positive!)
# No_1=5, No_2=5 → 5-5=0 (not >0) → prints 5-5=0

# SIMPLER APPROACH using abs():
# print("The answer is =", abs(No_1 - No_2))  # abs() always returns positive value