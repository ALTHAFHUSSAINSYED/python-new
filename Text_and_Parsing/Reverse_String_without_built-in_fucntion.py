"""
CONCEPT: String Reversal Techniques
Demonstrates two approaches to reverse a string: slicing and iteration.
Think of reading text backwards - "hello" becomes "olleh".

ANALOGY: Like reading a word in a mirror - the letters appear in opposite order.
Method 1 uses Python's shortcut ([::-1]), Method 2 walks through each letter backwards.

EXAMPLE: Input "Python" → Output "nohtyP"
"""

# Write a Python program to reverse a string without using built-in functions.

#Reversing String using built-in function -> String is immutable there is no built-in function.
user_input = input ("Enter the String = ")  # Get string from user (e.g., "hello")
reversed_String = user_input[::-1]  # Reverse string using slicing with step -1: "olleh"
print( " " + reversed_String)  # Print reversed string with leading space

for each_char in user_input[::-1] :  # Alternative: Loop through reversed string character by character
    print(each_char, end = " ")  # Print each character with space separator (outputs: "o l l e h ")
# NOTE: Title says "without built-in functions" but [::-1] IS a built-in slicing feature!
# True manual reversal would use: result = ""; for char in user_input: result = char + result



