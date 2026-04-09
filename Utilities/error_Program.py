"""
CONCEPT: Bug Demonstration Program
Shows a common IndexError bug - loop goes beyond list bounds causing crash.
Think of this as a "what NOT to do" example demonstrating off-by-one errors.

ANALOGY: Like trying to read page 11 of a 10-page book - the page doesn't exist,
so you get an error. The program tries to access index 5 in a list with only 5 elements (0-4).

BUG: counter <= b should be counter < b (off-by-one error)
When counter=5 and b=5, it tries n[5] but valid indices are 0-4 only!
"""

# Find what's Wrong in the Program?
n = input("Enter the characters = ")  # Get string from user (e.g., "hello" has length 5)
b=len(n)  # Store length of string (e.g., b=5)
counter = 0  # Initialize loop counter starting from 0
while counter <= b :  # BUG HERE! Should be counter < b (goes one index too far!)
    print(n[:counter])  # Slice string from start to counter: "", "h", "he", "hel", "hell", "hello"
    counter += 1  # Increment counter: 0→1→2→3→4→5→6... (will cause IndexError!)
    # When counter=6 and b=5, loop exits; but slicing n[:6] is safe (Python allows over-slicing)
    # However, if code used n[counter], it would crash at n[5] for 5-char string!

print('Hello' + 'DXC')  # String concatenation: outputs "HelloDXC"
print(10//3)  # Integer division (floor division): 10÷3 = 3 (drops decimal)
print(2 ** 3)  # Exponentiation: 2³ = 8

a = set()  # Create empty set (not a dict - {} would be dict, set() is explicit)
print(type(a))  # Print type: <class 'set'>