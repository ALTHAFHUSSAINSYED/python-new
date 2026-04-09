'''
CONCEPT: Using map() with lambda to Square Numbers
===================================================
ANALOGY: Think of map() as an assembly line where each number passes through a machine
(lambda function) that squares it. Input: [2, 3, 4] → Machine squares each → Output: [4, 9, 16]

map() applies a function to every item in a list.
lambda creates a small anonymous function without def.
'''

# Given a list of numbers, return a new list with the square of each number.

def square(num):  # Function to square all numbers in list
    lambda_func = lambda x: x ** 2  # Lambda function: takes x, returns x squared
    # lambda x: x ** 2 is equivalent to: def square_it(x): return x ** 2
    
    squared = list(map(lambda_func,num,))  # Apply lambda to each element
    # map(lambda_func, num) applies lambda to each number in num
    # Example: map(lambda_func, [2, 3, 4]) → applies x**2 to each
    # Results: [4, 9, 16]
    # list() converts map object to list
    
    return squared

user_input = list(map(int,input("Enter the Numbers = ").split()))  # Get numbers from user
# Example: "2 3 4 5" → ["2", "3", "4", "5"] → [2, 3, 4, 5]

print(square(user_input))  # Display squared numbers
# Input: [2, 3, 4, 5] → Output: [4, 9, 16, 25]


