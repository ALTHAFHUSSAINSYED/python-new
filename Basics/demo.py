'''
🧪 CONCEPT: Bitwise AND Assignment (&=) with Global Variables
===============================================================
ANALOGY: Think of bitwise AND (&) like a DOUBLE-PADLOCK system.
Both padlocks must be OPEN (1) for the gate to open. If even one is CLOSED (0), gate stays CLOSED.

REAL-WORLD COMPARISON:
- Bitwise AND → Security checkpoint where ALL conditions must be true
- y &= x → Update password by combining two security keys

BITWISE AND TRUTH TABLE:
  20 in binary: 10100
& 10 in binary: 01010
= Result:       00000 (0 in decimal)

Only when BOTH bits are 1, result is 1. Otherwise, result is 0.

COMPOUND ASSIGNMENT:
y &= x  →  y = y & x  (Shorthand notation)
'''

y = 20  # Initialize variable y with value 20 (binary: 10100)
x = 10  # Initialize variable x with value 10 (binary: 01010)
y &= x  # Bitwise AND assignment: y = y & x → 20 & 10 = 0 (no matching 1s in same positions)
def my_function():  # Define a function named my_function
    print("Inside Function :", y)  # Print the value of y (which is now 0 after AND operation)
my_function()  # Call the function

# OUTPUT: Inside Function : 0
# Explanation: 20 & 10 → 10100 & 01010 = 00000 = 0

