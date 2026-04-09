'''
CONCEPT: Even/Odd Number Checker Function
==========================================
ANALOGY: Think of even numbers as pairs of socks - they divide perfectly by 2 with no
leftover. Odd numbers are like having one extra sock - division by 2 leaves a remainder.

EVEN: divisible by 2 (remainder 0) → 2, 4, 6, 8, 10...
ODD: not divisible by 2 (remainder 1) → 1, 3, 5, 7, 9...
'''

# Write a function check_even_odd(num) that prints whether the number is even or odd.

def checker(num):  # Function to check if number is even or odd
    if num % 2 == 0:  # Modulo operator % gives remainder of division
        # num % 2 == 0 means number divides evenly by 2 (no remainder)
        # Example: 8 % 2 = 0 (even), 7 % 2 = 1 (odd)
        return  f"{num} is an even number"
    else:  # If remainder is not 0 (meaning remainder is 1)
        return f"{num} is an odd number"

print(checker(int(input("Enter the Number = "))))  # Get input, check, display result
# Example: Input 8 → Output: "8 is an even number"
# Example: Input 7 → Output: "7 is an odd number"