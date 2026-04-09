'''
CONCEPT: Triangle Area Calculator
==================================
ANALOGY: Think of triangle area like finding space needed for a triangular tent:
- Base (breadth) = Width of tent floor
- Height = Tent pole height (perpendicular to base)
- Area = Amount of canvas needed for floor

Formula: Area = (1/2) × base × height

Why divide by 2?
- Rectangle area = base × height
- Triangle is half a rectangle (diagonal cut)
- So triangle area = (rectangle area) / 2

Example: base=10, height=6
- Rectangle would be: 10 × 6 = 60
- Triangle is half: 60 / 2 = 30
'''

# Area of Traingle formula " 1/2 * breadth * Height "

Breadth = int(input("Breadth of the traingle"))  # Get base width of triangle
# ANALOGY: Measuring tent floor width

Height  = int (input("Height of the traingle"))  # Get perpendicular height
# ANALOGY: Measuring tent pole height from base to peak

Area = 1/2 * Breadth * Height  # Calculate area using formula
# 1/2 = 0.5 (half of rectangle)
# ANALOGY: Calculating canvas needed for triangular floor

print ("Area of Traingle is", Area)  # Display calculated area
# ANALOGY: Telling how much canvas to buy

# Example: Breadth=10, Height=6
# Area = 0.5 * 10 * 6 = 30 square units