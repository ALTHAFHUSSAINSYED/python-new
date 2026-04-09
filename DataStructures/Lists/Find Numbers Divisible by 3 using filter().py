'''
CONCEPT: Filtering Numbers Divisible by 3 using filter() and lambda
====================================================================
ANALOGY: Think of filter() as a quality control inspector on an assembly line - it checks
each item (number) and only lets through those that meet the criteria (divisible by 3).

filter() takes two arguments:
1. A function that returns True/False (the test)
2. A collection to test (the data)

lambda is an anonymous (unnamed) function written in one line.
'''

# : Given a list of integers, use filter() and lambda to return only the numbers divisible by 3.

def numbers_divisibe_by_3(nums):  # Function to filter numbers divisible by 3
    return list(filter(lambda x : x % 3 == 0,nums))  # filter() with lambda function
    # lambda x : x % 3 == 0 → anonymous function that checks if x is divisible by 3
    # x % 3 == 0 → modulo operator checks if remainder is 0 (divisible)
    # filter() applies lambda to each number, keeping only those where lambda returns True
    # list() converts filter result to list

user_input= int(input("Enter the Range Number = "))  # Get upper limit from user
# Example: Enter 20 → creates range 1 to 20
List = range(1,user_input+1)  # Create sequence from 1 to user_input (inclusive)
# range(1, 21) → 1, 2, 3, ..., 20
print(numbers_divisibe_by_3(List))  # Display numbers divisible by 3: [3, 6, 9, 12, 15, 18]
