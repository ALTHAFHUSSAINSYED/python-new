'''
CONCEPT: Multiplication Table using While Loop
===============================================
ANALOGY: Think of this like counting on your fingers repeatedly. You start with 1 finger
and multiply it by your number, then 2 fingers and multiply, and so on up to 10 fingers.

This is the same program as Multiplication.py - generates multiplication table 1 to 10.
'''

# while_multiplication - Generate multiplication table for user input number
n = int(input("Enter the number : "))  # Take number input (e.g., 7 for 7's table)
count = 1  # Initialize counter at 1 (start from 1 × n)

while count <= 10:  # Loop continues while count is less than or equal to 10
    print(n, "*", count, "=", n * count)  # Display: n * count = result
    # Example: 7 * 1 = 7, 7 * 2 = 14, 7 * 3 = 21, ...
    count = count + 1  # Increment counter by 1 (move to next multiplication)

# Example output for n = 3:
# 3 * 1 = 3
# 3 * 2 = 6
# 3 * 3 = 9
# ... (continues until)
# 3 * 10 = 30

