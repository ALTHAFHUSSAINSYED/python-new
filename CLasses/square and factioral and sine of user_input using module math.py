'''
Question 4:
Using the math module, write a Python program to:
Take a number input from the user.
Print the square root, factorial, and the sine of the number.
'''
import math


user_input = int(input("Enter the Number = "))
print(f"Square root of {user_input} is = {math.sqrt(user_input)}")
print(f"Factorial of {user_input}! is = {math.factorial(user_input)}")
print(f"Sin of {user_input} is = {math.sin(user_input)}")

