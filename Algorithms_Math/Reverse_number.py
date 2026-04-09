'''
CONCEPT: Number Reversal
=========================
ANALOGY: Think of reversing a number like reading text backwards:
- 123 → "321" (read right to left)
- Process: Extract each digit from right, build new number from left

Algorithm:
1. Extract rightmost digit using modulo (% 10)
2. Remove that digit from original using integer division (// 10)
3. Add extracted digit to reversed number (multiply by 10 and add)
4. Repeat until no digits left

Example: 456 → 654
- Extract 6: rev = 0*10+6 = 6
- Extract 5: rev = 6*10+5 = 65
- Extract 4: rev = 65*10+4 = 654
'''

# Number can be reversed by while condition
n = int(input("Enter the number = "))  # Get number from user (e.g., 456)
# ANALOGY: Getting word to spell backwards

rev = 0  # Initialize reversed number to 0
# ANALOGY: Empty slate to write reversed number

while n > 0:  # Continue while digits remain
    # ANALOGY: Keep going while letters remain to reverse
    
    r = n % 10  # Extract last digit (rightmost)
    # % 10 gives remainder when divided by 10 (last digit)
    # Example: 456 % 10 = 6
    # ANALOGY: Reading rightmost letter
    
    n = n // 10  # Remove last digit from original number
    # // 10 performs integer division (shifts digits right)
    # Example: 456 // 10 = 45
    # ANALOGY: Crossing out processed letter
    
    rev = rev * 10 + r  # Build reversed number
    # Multiply by 10 to shift left (make room for new digit)
    # Add extracted digit to rightmost position
    # Example: rev=0 → 6 → 65 → 654
    # ANALOGY: Writing letters backwards one by one
    
# Example trace for 456:
# Iteration 1: r=6, n=45,  rev=0*10+6=6
# Iteration 2: r=5, n=4,   rev=6*10+5=65
# Iteration 3: r=4, n=0,   rev=65*10+4=654
# Stop (n=0)

print("Reversing a Number is = ",rev)  # Print reversed number (654)
# ANALOGY: Reading the backwards word we created