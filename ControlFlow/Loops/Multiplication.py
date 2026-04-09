'''
CONCEPT: Multiplication Table Generator using While Loop
=========================================================
ANALOGY: Think of this like writing times tables on a blackboard, one line at a time:
2 × 1 = 2
2 × 2 = 4
2 × 3 = 6
... (continues until 10)

While loop is like saying "while count hasn't reached 10, keep writing the next line".
'''

# Multiplication table of a given number based on while loop condition

number = int(input("Enter the number = "))  # Take number input (e.g., 5 for 5's table)
count = 1  # Initialize counter at 1 (start multiplication from 1)

while count <= 10:  # Loop continues while count is less than or equal to 10
    m = number * count  # Calculate: number × count (e.g., 5 × 1, 5 × 2, ...)
    print(number, "*", count, "=", m)  # Display: 5 * 1 = 5, 5 * 2 = 10, etc.
    count = count + 1  # Increment counter by 1 (count becomes 2, then 3, then 4...)
    # Without this line, infinite loop! (count stays 1 forever)

# Example output for number = 5:
# 5 * 1 = 5
# 5 * 2 = 10
# 5 * 3 = 15
# ...
# 5 * 10 = 50