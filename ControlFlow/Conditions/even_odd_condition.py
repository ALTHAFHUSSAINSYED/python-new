'''
CONCEPT: Even or Odd Number Checker
====================================
ANALOGY: Think of sharing cookies equally between 2 people. If no cookies are left over,
the number of cookies was even. If 1 cookie is left over, it was odd.

The modulo operator (%) gives us the "remainder" when dividing by 2:
- Even numbers: remainder is 0 (divisible by 2)
- Odd numbers: remainder is 1 (not divisible by 2)
'''

# Find if the number is even or odd based on condition
number = int(input("Enter any number = "))  # Take user input and convert to integer
if number % 2 == 0:  # Use modulo (%) to check remainder when divided by 2
    print(number, "is an even number")  # If remainder is 0, number is even (e.g., 4%2=0, 10%2=0)
else:
    print(number, "is an odd number")  # If remainder is 1, number is odd (e.g., 5%2=1, 11%2=1)