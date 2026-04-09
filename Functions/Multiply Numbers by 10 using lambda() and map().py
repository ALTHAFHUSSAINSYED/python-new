'''
CONCEPT: Using map() and lambda to Multiply by 10
==================================================
ANALOGY: Think of map() as a factory conveyor belt - each number (1,2,3...) passes
through a machine (lambda) that multiplies it by 10. Input: [1,2,3] → Output: [10,20,30]

This demonstrates functional programming - processing data without loops!
'''

# Given a list of integers, return a new list where each number is multiplied by 10 using map() and lambda.

def multipy_by_10(num):  # Function to multiply all numbers by 10
    multiply = list(map(lambda x : x * 10,num))  # Apply lambda to each element
    # lambda x : x * 10 creates anonymous function that multiplies x by 10
    # map() applies lambda to each number in num list
    # Example: map(lambda x: x*10, [1,2,3]) → [10, 20, 30]
    # list() converts map object to list
    return multiply

number = int(input("Enter the Number = "))  # Get range limit from user
# Example: Enter 5 → creates list [1, 2, 3, 4, 5]

user_input = []  # Initialize empty list

for i in range(1,number+1):  # Loop from 1 to number (inclusive)
         elements = i  # Current number (not really used)
         user_input.append(i)  # Add i to list
# Example: number=5 → user_input becomes [1, 2, 3, 4, 5]

print(multipy_by_10(user_input))  # Display multiplied numbers
# Input: [1, 2, 3, 4, 5] → Output: [10, 20, 30, 40, 50]
