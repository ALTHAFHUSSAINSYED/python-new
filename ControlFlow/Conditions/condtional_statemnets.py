'''
1. Sum of The Digits - 2
=========================
CONCEPT: Conditional Statements with String Indexing
ANALOGY: Think of a number like a train - each digit is a carriage. This program
counts how many carriages there are, then adds them up accordingly.

Problem: Given an integer between 0 and 1000, write a program to print the sum of its digits.
Input: Single integer
Output: Sum of all digits
Example: 123 → 1+2+3 = 6
'''

num = (input("Enter the Number = "))  # Take input as string (not int) to access individual digits
one_digit_num = len(num)  # Get length of number (how many digits)
two_digit_num = len(num)  # Same as above (redundant variable, but kept for clarity)
three_digit_num = len(num)  # Same as above (redundant variable, but kept for clarity)

if one_digit_num == 1:  # If number has only 1 digit (e.g., "5")
    print(num)  # Just print the single digit (no addition needed)
elif two_digit_num == 2:  # If number has 2 digits (e.g., "45")
    print(int(num[0]) + int(num[1]))  # Add first digit (num[0]) + second digit (num[1])
    # Example: "45" → int("4") + int("5") = 4 + 5 = 9
elif three_digit_num == 3:  # If number has 3 digits (e.g., "123")
    print(int(num[0]) + int(num[1]) + int(num[2]))  # Add all three digits
    # Example: "123" → int("1") + int("2") + int("3") = 1 + 2 + 3 = 6
else:  # If number has 4 digits (e.g., "1000")
    print(int(num[0]) + int(num[1]) + int(num[2]) + int(num[3]))  # Add all four digits
    # Example: "1000" → int("1") + int("0") + int("0") + int("0") = 1 + 0 + 0 + 0 = 1



