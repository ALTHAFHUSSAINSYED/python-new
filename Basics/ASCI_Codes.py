# ASCII CODES OR UNICODE :
'''
CONCEPT: ASCII (American Standard Code for Information Interchange)
=========================================================================
ANALOGY: Think of ASCII like a dictionary where each letter/symbol has a unique number.
Just like how 'A' in a real dictionary might be on page 1, in ASCII 'A' has number 65.

--> In programming every character stores in the form of numeric ASCII Code.
--> There are two methods in the ASCII Code which converts the ASCII Code to
Alphabets and Alphabets to Numeric ASCII Codes
--> ord() --> Method used to find the character's numeric value (Character → Number)
--> chr() --> Method used to convert ASCII Codes to Characters (Number → Character)

ASCII VALUE RANGES:
48 - 57   → numbers (0-9)
65 - 90   → capital letters (A-Z)
97 - 122  → small letters (a-z)
Rest of the values reserved for Special Characters
'''

print(ord("A"))  # Convert character 'A' to its ASCII value: 65
print(ord("z"))  # Convert character 'z' to its ASCII value: 122
print(chr(78))  # Convert ASCII value 78 to its character: 'N'
print(chr(88))  # Convert ASCII value 88 to its character: 'X'

for i in range(65, 69):  # Outer loop: iterate through ASCII values 65-68 (A, B, C, D)
    for j in range(97, 102):  # Inner loop: iterate through ASCII values 97-101 (a, b, c, d, e)
        print(chr(j), end=" ")  # Print lowercase letters with space, no newline
    print(chr(i), end=" ")  # Print uppercase letter after inner loop completes, with space
    