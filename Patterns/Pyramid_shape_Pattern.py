"""
CONCEPT: Centered Pyramid Pattern
Creates a symmetrical pyramid shape using stars, centered with leading and trailing spaces.
Think of building a triangle from top (apex) to bottom (base), perfectly centered.

ANALOGY: Like stacking blocks to build the Egyptian pyramids - start with 1 block at the top,
add 2 in the next row, 3 in the next, etc., always keeping it centered.

EXAMPLE: For num=4, output:
    
   * 
  * * 
 * * * 
* * * * 
"""

num = 4  # Height of the pyramid (number of rows)
for i in range(num+1) :  # Loop from 0 to 4 (5 rows total)
    spaces =  " " * (num - i)  # Create decreasing leading spaces: 4, 3, 2, 1, 0 (centers the pyramid)
    print(spaces + i * "* " + spaces )  # Print: spaces + stars (i stars) + spaces (symmetric centering)