'''
CONCEPT: Palindrome Number Checker
===================================
ANALOGY: Think of palindrome like a word that reads same forwards and backwards:
- "RACECAR" = Same both ways (palindrome)
- 121 = Reads same forwards (121) and backwards (121)
- 123 = Different backwards (321) - NOT palindrome

Algorithm:
1. Store original number
2. Reverse the digits
3. Compare original with reversed
4. If same → palindrome, if different → not palindrome

Examples: 121, 1331, 12321 are palindromes
          123, 456, 789 are NOT palindromes
'''

# find a number is a palindrome number or not

n = int(input("Enter the number = "))  # Get number from user (e.g., 121)
original_n = n  # Store original number for later comparison
# ANALOGY: Taking photo of number before manipulating it

rev = 0  # Initialize reversed number to 0
# ANALOGY: Empty container to build reversed number

while n > 0:  # Continue until all digits processed
  # ANALOGY: Process each digit one by one
  
  r = n % 10  # Extract last digit
  # Example: 121 % 10 = 1
  # ANALOGY: Taking rightmost digit
  
  n = n // 10  # Remove last digit
  # Example: 121 // 10 = 12
  # ANALOGY: Shifting number right, removing processed digit
  
  rev = rev * 10 + r  # Build reversed number
  # rev * 10 makes space for new digit on right
  # + r adds the digit
  # Example: rev=0 → rev=0*10+1=1 → rev=1*10+2=12 → rev=12*10+1=121
  # ANALOGY: Building mirror image digit by digit

# Example trace for 121:
# n=121: r=1, n=12,  rev=0*10+1=1
# n=12:  r=2, n=1,   rev=1*10+2=12  
# n=1:   r=1, n=0,   rev=12*10+1=121
# Loop ends (n=0)

if original_n == rev :  # Compare original with reversed
    print(rev,"is a palindrome number")  # Same = palindrome
    # ANALOGY: Mirror image matches original
else:
    print(rev,"is not a palindrome number")  # Different = not palindrome
    # ANALOGY: Mirror image doesn't match original


