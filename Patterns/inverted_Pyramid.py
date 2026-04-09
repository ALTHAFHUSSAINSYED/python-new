"""
CONCEPT: Inverted Pyramid Pattern
Creates an upside-down pyramid that starts wide at the top and narrows to a point at the bottom.
Think of flipping a pyramid upside down - the base is now at the top.

ANALOGY: Like an ice cream cone shape - wide opening at top, pointed bottom. Or pouring sand
into a funnel - it starts spread out and converges to a narrow stream.

EXAMPLE: For num=4, output:
* * * * * * * 
  * * * * * 
    * * * 
      * 
"""

num = 4  # Height of the inverted pyramid
for i in range(num):  # Loop through 4 rows (0, 1, 2, 3)
    spaces = "  " * i  # Create increasing leading spaces: 0, 2, 4, 6 (shifts pattern right)
    print(spaces + (((num - i)*2)-1) * "* " + spaces )  # Print: spaces + odd number of stars + spaces
    # Star count: row 0: (4-0)*2-1=7 stars, row 1: 5 stars, row 2: 3 stars, row 3: 1 star (decreasing pyramid)

