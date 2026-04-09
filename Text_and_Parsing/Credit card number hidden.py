"""
CONCEPT: Credit Card Number Masker
Masks credit card numbers by replacing most digits with 'X', showing only last 4 digits.
Think of securing sensitive payment information while keeping identification possible.

ANALOGY: Like a receipt that shows "XXXX XXXX XXXX 1234" instead of the full card number -
protects privacy while still identifying which card was used.

EXAMPLE: Input "6146 6826 7279 5678" → Output "XXXX XXXX XXXX 5678"
"""

user_input = input("Enter the credit card number =")  # Get card number (e.g., "6146 6826 7279 5678")
# METHOD 1: Manual slicing and replacement
card_part1 = user_input[:4]  # Extract first 4 digits: "6146"
card_part2 = user_input[5:9]  # Extract second 4 digits: "6826" (skip space at index 4)
card_part3 = user_input[10:14]  # Extract third 4 digits: "7279"
card_part4 = user_input[14:19]  # Extract last part including last 4 digits: " 5678"
print(card_part1.replace("6146","XXXX"),card_part2.replace("6826","XXXX"),card_part3.replace("7279","XXXX"),card_part4)
# Replace first 3 parts with XXXX, keep last part: "XXXX XXXX XXXX  5678"

#method 2 - Simpler approach using multiplication
User_input2 = input("Enter the credit card number =")  # Get card number again
lastdigits = user_input[15:19]  # Extract only last 4 digits: "5678" (assumes 19-char format with spaces)
four = "X" * 4 + " "  # Create "XXXX " pattern (4 X's plus space)
print(four * 3+lastdigits)  # Print "XXXX " 3 times + last 4 digits: "XXXX XXXX XXXX 5678"
