"""
CONCEPT: Number Pyramid Pattern
Creates a centered pyramid using repeated numbers (not stars). Each row displays the row number.
Think of building a pyramid where each level is labeled with its level number.

ANALOGY: Like numbering floors in a pyramid-shaped building - floor 1 at top has "1" written once,
floor 2 has "2" written three times, floor 3 has "3" written five times (odd number pattern).

EXAMPLE: For num=5, output:
    1 
   2 2 2 
  3 3 3 3 3 
 4 4 4 4 4 4 4 
5 5 5 5 5 5 5 5 5 
"""

num = 5  # Height of the number pyramid
for i in range(1,num+1):  # Loop from 1 to 5 (row numbers)
    spaces = " " * (num - i)  # Create decreasing leading spaces: 4, 3, 2, 1, 0 (centers pyramid)
    print(spaces + (str(i) + " ") * (2 * i - 1) + spaces)  # Print: spaces + number repeated (2i-1) times + spaces
    # Number count follows odd pattern: 1, 3, 5, 7, 9 (formula: 2*i - 1)

''''
# ALTERNATIVE APPROACH (commented out - same logic, different formatting)
num = 5
for i in range(1, num + 1):
    spaces = " " * (num - i)  # Leading spaces
    numbers = (str(i) + " ") * (2 * i - 1)  # Correct formula for pyramid
    print(spaces + numbers.strip())  # Print correctly aligned pyramid
'''