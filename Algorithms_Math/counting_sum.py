'''
CONCEPT: Counting Digits in a Number
=====================================
ANALOGY: Think like counting how many bills are in your wallet:
- Number 456 has 3 digits (like having 3 bills)
- Extract each digit one by one and count
- Don't add values, just count how many digits exist

Algorithm:
1. Extract each digit using % 10
2. Remove digit using // 10
3. Increment counter for each digit
4. Repeat until no digits left
'''

# Counting Sum of the numbers (Note: Actually counts DIGITS, not sum)
number = int(input("Enter the Number = "))  # Get number from user
initial_num = number  # Store original for display later
sum = 0  # Counter for number of digits (misleading variable name - should be 'count')

while number > 0 :  # Loop until all digits processed
      r = number % 10  # Extract last digit (not actually used for counting)
      # ANALOGY: Looking at each bill
      number = number // 10  # Remove last digit
      # ANALOGY: Setting aside counted bill
      sum = sum + 1  # Increment digit counter
      # ANALOGY: Adding 1 to tally for each bill

print(initial_num,'Sum of Digits is', sum)  # Display count (misleading message - says "sum" but shows count)
# Note: This counts digits, doesn't sum their values
# Example: 456 → outputs "3" (3 digits), NOT 15 (4+5+6)

