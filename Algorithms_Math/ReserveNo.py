'''
CONCEPT: Number Reversal + Palindrome Check
ANALOGY: Mirror test - is number same when reflected?
'''
#Reverse a Number
Number = int(input("Enter the Number = "))  # Get number
m = Number  # Save original
rev = 0  # Reversed number
while  Number > 0 :  # Extract digits
    r = Number % 10  # Last digit
    Number = Number // 10  # Remove last digit
    rev = rev * 10 + r  # Build reversed

if m == rev :  # Compare original with reversed
     print("Number is a Palindrome")  # Same = palindrome (121 = 121)
else :
      print("Not a Palindrome")  # Different (123 ≠ 321)
