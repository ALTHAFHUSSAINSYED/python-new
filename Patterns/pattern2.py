"""
CONCEPT: Pattern Generation Playground
This file demonstrates various star pattern designs using nested loops and string multiplication.
Think of it like an ASCII art studio - using simple characters (stars, spaces) to create visual shapes.

ANALOGY: Imagine building shapes with LEGO blocks arranged in rows, where each row has specific
number of blocks and spacing to create triangles, pyramids, and hollow patterns.
"""

#Printing Pattern to form triangle

# Pattern 1: Hollow triangle (rows 3-4 have spaces between stars)
num = 5  # Number of rows in the pattern
for i in range(1,num+1):  # Loop through rows 1 to 5
    spaces = " " * (num - i)  # Create leading spaces (unused in this version)
    if i == 3 or i == 4 :  # For rows 3 and 4, create hollow effect
        print("* " + " " * (2*(i - 2)) + "*")  # Print star, spaces in between, and star
    else :  # For other rows (1, 2, 5)
        print( i * "* ")  # Print solid stars (row 1: *, row 2: * *, row 5: * * * * *)




# Pattern 2: Hollow diamond/box shape
n = int(input("Enter the Number = "))  # Get the size of pattern from user
print("* ")  # Print top single star
for i in range(n-2) :  # Loop for middle rows (excluding top and bottom)
    spaces = "  " * i  # Create expanding spaces between stars
    print("* " + spaces + "* ")  # Print star, spaces, star to create hollow effect
print("* " * n)  # Print bottom row with n stars (full base)

# Pattern 3: Right-aligned inverted triangle
num = int(input("Enter the Number = "))  # Get pattern size
count = num+1  # Initialize counter (starts higher than num)
for i in range(num) :  # Loop through rows
    space = "  " * i  # Create increasing leading spaces (right-align)
    count -= 1  # Decrease star count for each row
    print( space + count * "* ")  # Print spaces + decreasing stars (inverted triangle)


# Pattern 4: Right-aligned inverted triangle (alternative approach)
num2 = 5  # Fixed size pattern
for f in range(num2):  # Loop through 5 rows
    spacing = "  " * f  # Create increasing spaces (right-align)
    stars = "* " * (num2-f)  # Decrease stars: 5, 4, 3, 2, 1
    print(spacing + stars )  # Print right-aligned inverted triangle

# Pattern 5: Left-aligned inverted triangle (no spacing)
num4 = 5  # Fixed size pattern
for m in range(num4) :  # Loop through 5 rows
    spaced = "  " * m  # Create spacing variable (but not used!)
    star = "* " * (num4-m)  # Decrease stars: 5, 4, 3, 2, 1
    print(star)  # Print only stars (left-aligned inverted triangle)
