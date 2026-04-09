"""
CONCEPT: X-Pattern (Cross) Generator - Alternative Implementation
Creates an X or bow-tie pattern with expanding then contracting diagonal lines.
Same output as Cross_Pattern.py but with slightly different width calculation.

ANALOGY: Like tying a bow tie or hourglass - the fabric spreads out at top and bottom,
but narrows in the middle. Stars mark the edges of the fabric.

EXAMPLE: For num=4, output:
*          *
* *      * *
*  *    *  *
*   *  *   *
*   *  *   *
*  *    *  *
* *      * *
*          *
"""

num = 4  # Size of the cross pattern
width = num * 2 + 3  # Total width calculation: 4*2+3 = 11 characters (ensures symmetry)

# Upper half: expanding diagonal (X opens up)
for i in range(num) :  # Loop through rows 0 to 3
    if i == 0 :  # First row special case
        left = "*"  # Single star on left side
    else :  # For rows 1, 2, 3
        left = "*" + " " * i + "*"  # Create expanding gap: "* *", "*  *", "*   *"
    space = " " * (width - 2 * len(left))  # Calculate center gap to maintain total width
    print(left + space + left)  # Print: left pattern + center space + right pattern (mirror)

# Lower half: contracting diagonal (X closes in)
for i in range(num-1,-1,-1):  # Loop backwards from 3 to 0 (mirrors upper half)
    if i == 0 :  # Last row special case
        left = "*"  # Single star on left side
    else :  # For rows 3, 2, 1 (going backwards)
        left = "*" + " " * i + "*"  # Create contracting gap: "*   *", "*  *", "* *"
    space = " " * (width - 2 * len(left))  # Calculate center gap
    print(left + space + left)  # Print mirrored pattern (creates bottom half of X)