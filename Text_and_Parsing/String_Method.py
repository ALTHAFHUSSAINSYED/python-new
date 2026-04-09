"""
CONCEPT: String Methods Demo
Comprehensive demonstration of Python's built-in string manipulation methods.
Think of strings as text objects with superpowers - built-in tools for checking, changing, and analyzing text.

ANALOGY: Like a Swiss Army knife for text - each method is a specialized tool for a specific
text operation (checking digits, changing case, replacing words, removing spaces, etc.).
"""

# String Methods :

# Variable.isdigit()--> it checks whether all the characters in the string are digits or not.
a = "4567"  # String containing only digits
print(a.isdigit())  # Returns True (all characters are 0-9)

# lower() and upper()--> it convert uppercase to lowercase and lowercase to uppercase.
b = "ALTHAF HUSSAIN"  # Uppercase string
print(b.lower())  # Convert to lowercase: "althaf hussain"
print(b.upper())  # Convert to uppercase: "ALTHAF HUSSAIN" (already upper, no change)

# Variable.replace("old value","New value")--> it replaces old characters with new characters
c = "Hello Althaf"  # Original string
print(c.replace("Althaf","Hussain"))  # Replace "Althaf" with "Hussain": "Hello Hussain"

# startswith() and endswith()--> to check the starting and ending characters of the string
d = "Hello He is Althaf"  # Sample string
print(d.startswith("Hello"))  # Returns True (string starts with "Hello")
print(d.endswith("Althaf"))  # Returns True (string ends with "Althaf")

# strip()--> helps to remove white spaces in starting and ending positions.
a = "        SD.ALTHAF"  # String with leading spaces
b = a.strip()  # Remove leading and trailing whitespace
print(b)  # Outputs "SD.ALTHAF" (spaces removed)

# String Extended Slicing Variable[starting_index : ending_index : step or difference]
A = "HELLOMYNAMEISNICK"  # Sample string (17 characters)
print(A[0:-1:2])  # Slice from index 0 to -1 (last char excluded) with step 2: "HLOYAESNC" (every 2nd char)

# String Reversing by negative index.
A = "ALTHAF"  # String to reverse
print(A[::-1])  # Reverse entire string using negative step: "FAHTLA"