'''
CONCEPT: Absolute Difference Calculator
ANALOGY: Distance between two points on number line (always positive)
abs() removes negative sign: abs(-5) = 5, abs(5) = 5
'''
'''
10.Finding Difference
Write a program to print the absolute difference between the two
given numbers. (Absolute difference is the difference without the
negative sign)
Input
The first line of the input will be an integer N1.
The second line of the input will be an integer N2.
Output
Print the absolute difference of the given two numbers.
'''
num1 = int(input("Enter the Number1 = "))  # First number
num2 = int(input("Enter the Number2 = "))  # Second number
print(abs(num1 - num2))  # Absolute difference (always positive)
# abs() = absolute value function
# Example: abs(5 - 10) = abs(-5) = 5
# Example: abs(10 - 5) = abs(5) = 5
