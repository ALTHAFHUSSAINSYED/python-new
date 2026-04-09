'''
CONCEPT: Circle Area Calculator | Formula: A = πr²
ANALOGY: Pizza size - bigger radius = more pizza area
'''
# To Find the Area of Circle the formula is math.pie * radius * radius
import math  # Import for π constant
radius = int(input("Enter the radius of the circle = "))  # Distance from center to edge
Area = math.pi * radius ** 2  # π × r² | math.pi ≈ 3.14159
print("Area of circle is = ", Area)  # Square units