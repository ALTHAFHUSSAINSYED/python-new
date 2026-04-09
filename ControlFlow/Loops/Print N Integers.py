'''
CONCEPT: Print Integers from 1 to N
====================================
ANALOGY: Think of this like counting steps while climbing stairs. If you have to climb
10 steps, you count: "1, 2, 3, 4, 5, 6, 7, 8, 9, 10" - one number per step.

Problem: Print N Integers
Write a program to print integers from 1 to the given integer (N).

Input: Single positive integer N
Output: N lines, each containing one integer (1, 2, 3, ..., N)
'''

num = int(input("Enter the Number = "))  # Take user input (e.g., 5)

for i in range(1, num + 1):  # Loop from 1 to num (inclusive)
    # range(1, num+1) generates: 1, 2, 3, ..., num
    # Note: range is exclusive of end value, so we use num+1 to include num
    # Example: range(1, 6) gives 1, 2, 3, 4, 5 (stops before 6)
    print(i)  # Print current number

# Example: if num = 5
# Output:
# 1
# 2
# 3
# 4
# 5