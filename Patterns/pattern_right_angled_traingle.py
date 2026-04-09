"""
CONCEPT: Solid Right-Angled Triangle Pattern
Creates a right-angled triangle shape with stars growing from 0 to N rows.
Think of stairs or steps going upward - each row adds one more star.

ANALOGY: Like building a staircase with blocks - start with nothing, add 1 block,
then 2 blocks, then 3, etc. Each row is one step higher than the previous.

EXAMPLE: For n=5, output:

 *
 * *
 * * *
 * * * *
 * * * * *
"""

'''
# OLD APPROACH using while loop (commented out - kept for reference)
11.Solid Right Angled Triangle
Given an integer number (N) as input. Write a program to print the
right-angled triangular pattern of N lines using an asterisk(*)
character.
Input
The first line of input will contain a positive integer.
Output
The output should be N lines with an asterisk(*) character printing in
a right-angled triangular pattern.
Note: There is a space after each asterisk(*) character.


num = int(input("Enter the number = "))
count = 0
while count < num :
    print("* " * count)
    count += 1
'''

n = int(input("Enter the number = "))  # Get height of triangle from user
for i in range(n+1) :  # Loop from 0 to n (n+1 rows total)
    print(" *" * i)  # Print i stars: row 0: empty, row 1: *, row 2: * *, row 3: * * *, etc.