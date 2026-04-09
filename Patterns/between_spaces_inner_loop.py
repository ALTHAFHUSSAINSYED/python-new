"""
CONCEPT: Hollow Right-Angled Triangle with Nested Loops
Creates a right-angled triangle with only the borders visible (hollow interior).
Uses nested loops - outer for rows, inner for columns to decide star placement.

ANALOGY: Like building a triangular picture frame - you only put material on the edges
(left edge, diagonal edge, bottom edge) and leave the inside empty (spaces).

EXAMPLE: For num=5, output:
* 
*   * 
*     * 
*       * 
* * * * * 
"""

num = 5  # Height of the hollow triangle
for i in range(1, num + 1):  # Outer loop: rows 1 to 5
    for j in range(1, num + 1):  # Inner loop: columns 1 to 5 (decides what to print in each position)
        if j == 1 or j == i or i == num:  # Print star if: left edge (j==1), diagonal (j==i), or bottom row (i==num)
            print("*", end=" ")  # Print star with space (no newline)
        else:  # For interior positions
            print(" ", end=" ")  # Print space (creates hollow effect)
    print()  # Move to next row (newline after each row completes)