"""
CONCEPT: Mixed Character Right-Angled Triangle
Creates a right-angled triangle where most rows use stars (*) but the last row uses pluses (+).
Think of highlighting the final row with a different symbol to make it stand out.

ANALOGY: Like building stairs where each step is marked with *, but the top platform
is marked with + signs to show you've reached the destination.

EXAMPLE: For num=4, output:
* 
* * 
* * * 
+ + + + 
"""

'''
Write a program that reads a number N and prints a Right
Angled Triangle of N rows using stars ( * ) and pluses ( + ).
The first N - 1 rows contains stars ( * ) and the Nth row
contains pluses ( + ).
Input
The input will be a single line containing an integer representing N .
Output
The output should be N rows containing stars ( * ) and pluses
( + ) as a Right Angled Triangle shown in the sample output.
'''

num = int(input("Enter the Number = "))  # Get height of triangle from user
for i in range(1,num) :  # Loop from 1 to num-1 (all rows except last)
    print(i)  # Print the row number (debugging leftover - displays row index)
    print(i * "* ")  # Print i stars: row 1: *, row 2: * *, row 3: * * *, etc.
    final_count =  i +1  # Calculate next row number (will be num at end of loop)
print(final_count * "+ ")  # Print last row with pluses instead of stars

