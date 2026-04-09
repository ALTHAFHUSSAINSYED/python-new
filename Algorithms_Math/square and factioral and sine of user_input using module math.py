'''
CONCEPT: Math Module Functions Demo
ANALOGY: Scientific calculator functions - sqrt, factorial, trigonometry
'''
'''
Question 4:
Using the math module, write a Python program to:
Take a number input from the user.
Print the square root, factorial, and the sine of the number.
'''
import math  # Import math module for advanced functions


user_input = int(input("Enter the Number = "))  # Get number
print(f"Square root of {user_input} is = {math.sqrt(user_input)}")  # √n
# math.sqrt(16) = 4.0
print(f"Factorial of {user_input}! is = {math.factorial(user_input)}")  # n!
# math.factorial(5) = 5×4×3×2×1 = 120
print(f"Sin of {user_input} is = {math.sin(user_input)}")  # sin(n radians)
# math.sin() expects radians, not degrees

