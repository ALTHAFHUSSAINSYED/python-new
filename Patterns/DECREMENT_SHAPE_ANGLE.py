"""
CONCEPT: Inverted Right-Angled Triangle (Decrementing Pattern)
Creates a right-angled triangle that decreases from wide to narrow going down.
Think of the reverse of a staircase - starts tall and gets shorter.

ANALOGY: Like a countdown or eating slices from a pizza - start with 5 stars,
then 4, then 3, 2, 1. Each row has fewer stars than the previous.

EXAMPLE: For num=5, output:
 *  *  *  *  * 
 *  *  *  * 
 *  *  * 
 *  * 
 * 
"""

num = 5  # Height of the inverted triangle (number of starting stars)
for i in range(num):  # Loop through 5 rows (0, 1, 2, 3, 4)
    print((num - i) * " * ")  # Print decreasing stars: 5 stars, 4 stars, 3, 2, 1 (inverted triangle)