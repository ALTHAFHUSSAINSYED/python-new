'''
CONCEPT: Quadratic Equation Solver
===================================
ANALOGY: Think of quadratic equation like finding where a thrown ball hits ground:
- Ball follows parabolic path (curve)
- Equation ax² + bx + c = 0 describes path
- Roots = points where ball touches ground (x-axis)

Quadratic Formula:
x = [-b ± √(b² - 4ac)] / 2a

Two roots because:
- r1 uses + (addition): ball goes up then down
- r2 uses - (subtraction): alternate solution
- Sometimes ball hits ground twice (2 real roots)
- Sometimes misses (imaginary roots if discriminant < 0)

Components:
- a = coefficient of x² (curve steepness)
- b = coefficient of x (curve shift)
- c = constant (starting height)
- Discriminant = b² - 4ac (determines number of real roots)
'''

# To Find the Quadratic equation there are 2 formulas
# r1 = (-b + math.sqrt * (b ** 2 - 4 * a * c))  /2 * a
# r2 = (-b - math.sqrt * (b ** 2 - 4 * a * c)) / 2 * a

import math  # Import math module for sqrt() function

a = int(input("Enter the A value = "))  # Coefficient of x² term
# ANALOGY: How steep/flat the parabola curve is

b = int(input("Enter the B value = "))  # Coefficient of x term
# ANALOGY: How much curve shifts left/right

c = int(input("Enter the C value = "))  # Constant term
# ANALOGY: Starting height of ball

Formula_r1 = (-b + math.sqrt(b**2 - 4 * a * c ))/(2 * a)
# First root using + in numerator
# math.sqrt() = square root function
# b**2 = b squared
# Discriminant = b² - 4ac (value under square root)
# ANALOGY: First point where ball hits ground

Formula_r2 = (-b - math.sqrt(b**2 - 4 * a * c ))/(2 * a)
# Second root using - in numerator
# Same discriminant, different sign before sqrt
# ANALOGY: Second point where ball hits ground (if it bounces)

print (" Roots of Quadratic equation are = ",Formula_r1, Formula_r2 )
# Display both roots (x-values where y=0)

# Example: x² - 5x + 6 = 0
# a=1, b=-5, c=6
# Discriminant = 25 - 24 = 1
# r1 = (5 + 1) / 2 = 3
# r2 = (5 - 1) / 2 = 2
# Roots: x=2 and x=3 (ball hits ground at x=2 and x=3)