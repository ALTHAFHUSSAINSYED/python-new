'''
CONCEPT: Filtering Lists using filter() and Lambda Functions
=============================================================
ANALOGY: Think of filter() like a strainer/sieve in cooking. You pour mixed items through it,
and only items that meet the criteria (small enough) pass through. Here, only even numbers pass!

Lambda function: Small anonymous function (no name needed)
Syntax: lambda parameter: expression
Example: lambda x: x % 2 == 0  means "check if x is even"

filter() function: Tests each element with a function, keeps only those that return True
Syntax: filter(function, iterable)
'''

# Given a list of integers, use filter() and lambda to return only the even numbers from the list

def filter_even_num(num):  # Function to filter even numbers
    lambda_func = lambda x: x % 2 == 0  # Lambda: returns True if x is even, False if odd
    # x % 2 == 0 checks if remainder when divided by 2 is 0 (even number test)
    
    even_num = list(filter(lambda_func, num))  # filter() applies lambda to each element
    # Keeps only elements where lambda returns True (even numbers)
    # Example: [1, 2, 3, 4, 5, 6] → [2, 4, 6]
    return even_num  # Return list of even numbers

user_input = list(map(int, input("Enter the Numbers =").split()))  # Get numbers from user
# map(int, ...) converts each string to integer
# Example: "1 2 3 4 5" → [1, 2, 3, 4, 5]

print(filter_even_num(user_input))  # Display filtered even numbers