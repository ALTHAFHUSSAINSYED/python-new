'''
CONCEPT: Removing Negative Numbers using filter() and lambda
=============================================================
ANALOGY: Think of filter() as a bouncer at a club - only positive attitudes (numbers)
are allowed in! The bouncer (lambda function) checks each person (number) and only
lets in those with positive vibes (value > 0).

filter() is perfect for selective inclusion based on a condition.
'''

# Given a list of integers, use filter() and lambda to remove negative numbers.

def remove_negative_int(num):  # Function to filter out negative numbers
    negative_remove =list(filter(lambda x: x > 0,num))  # filter() with lambda condition
    # lambda x: x > 0 → anonymous function that checks if x is positive
    # x > 0 returns True for positive numbers, False for negative and zero
    # filter() keeps only numbers where lambda returns True (positive numbers)
    # list() converts filter result to list
    # Example: [-5, 3, -2, 8, 0, -1] → [3, 8]
    return negative_remove

user_input = list(map(int,input("Enter the Numbers =").split()))  # Get integers from user
# Example: "-5 10 -3 20 0 -8" → ["-5", "10", "-3", "20", "0", "-8"]
# map(int, ...) converts each string to integer → [-5, 10, -3, 20, 0, -8]
# list() converts map result to list
print(remove_negative_int(user_input))  # Display positive numbers: [10, 20]

