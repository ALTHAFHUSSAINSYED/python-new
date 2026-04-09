"""
CONCEPT: Solid Rectangle Pattern (Not a Cube!)
Creates a filled rectangle shape using stars - all rows are identical.
Think of drawing a horizontal line repeated multiple times (a solid block of stars).

ANALOGY: Like stacking identical shelves or layers of bricks - every row has exactly
the same number of stars, creating a rectangular/square solid shape.

EXAMPLE: For num=4, output:
* * * * 
* * * * 
* * * * 
* * * * 
"""

num = 4  # Number of rows in the rectangle
for i in range(num):  # Loop 4 times (rows 0, 1, 2, 3)
    print(num * "* ")  # Print 4 stars in each row (creates a 4x4 solid rectangle)