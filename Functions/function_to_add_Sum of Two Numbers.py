'''
CONCEPT: Simple Addition Function
==================================
ANALOGY: Think of this like a calculator function - you give it two numbers,
and it adds them together and displays the result.

This demonstrates basic function with parameters and print output.
'''

# Write a function add_numbers(a, b) that returns the sum of two numbers.

def sum(a,b):  # Function to add two numbers
    # a = first number parameter
    # b = second number parameter
    print("Sum of two numbers : ",a+b)  # Calculate a+b and display result
    # Example: sum(3, 2) → prints "Sum of two numbers : 5"
    # Note: This function PRINTS but doesn't RETURN - cannot store result in variable

sum(int(input("Enter the Number = ")),int(input("Enter the Number =")))  # Get two numbers
# First int(input()) gets first number and converts to integer
# Second int(input()) gets second number and converts to integer
# Both are passed directly to sum() function
# Example inputs: 3 and 2 → Output: Sum of two numbers : 5

#output :-
#Sum of two numbers : 5