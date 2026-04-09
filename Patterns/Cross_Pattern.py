"""
CONCEPT: X-Pattern (Cross) Generator
Creates a diamond/cross pattern where stars expand diagonally outward then mirror back inward.
Think of it as drawing an hourglass or bow-tie shape using stars and spaces.

ANALOGY: Like looking at a reflection in a vertical mirror - the top half creates expanding
diagonal lines, and the bottom half mirrors it back, creating an X or cross shape.

EXAMPLE: For num=4, output looks like:
*          *
* *      * *
*  *    *  *
*   *  *   *
*   *  *   *
*  *    *  *
* *      * *
*          *
"""

'''
# OLD APPROACH (commented out - kept for reference)
num =4
count = 2
for i in range(1,num+1):
    if i == 3 or i == 4 :
        print( "* " +"  " * (i -2 ) + "* " )
    else :
        space = "  " * 2 * (num - i)
        print(i * "* " + space )
for i in range(num):
    if i == 0 or i == 1 :
        print( "* " + "  " *  count +  "* ")
        count -= 1
    else :
        spaces = "  " * 2 * i
        print((num-i) * "* " + spaces )
'''

num = 4  # Size of the cross pattern (controls height/width)
# For num=4, the total width of each line is fixed at 2*num + 3 = 11 characters.
total_width = 2 * num + 3  # total_width = 11 (ensures symmetric pattern)

# Upper half of the pattern (expanding diagonal)
for i in range(num):  # Loop through rows 0 to 3
    if i == 0:  # First row special case
        left = "*"  # Single star on left
    else:  # For rows 1, 2, 3
        left = "*" + " " * i + "*"  # Create expanding gap: "* *", "*  *", "*   *"
    # Calculate the gap width so that the entire line becomes total_width characters.
    gap = " " * (total_width - 2 * len(left))  # Calculate center gap to maintain width
    print(left + gap + left)  # Print: left pattern + center gap + right pattern (mirror)

# Lower half: mirror of the upper half (contracting diagonal)
for i in range(num-1, -1,-1):  # Loop backwards 3 to 0 (mirrors the upper half)
    if i == 0:  # Last row special case
        left = "*"  # Single star on left
    else:  # For rows 3, 2, 1 (going backwards)
        left = "*" + " " * i + "*"  # Create contracting gap: "*   *", "*  *", "* *"
    gap = " " * (total_width - 2 * len(left))  # Calculate center gap
    print(left + gap + left)  # Print mirrored pattern (creates bottom half of X)

