'''
CONCEPT: Palindrome Checker Function
=====================================
ANALOGY: A palindrome is like a word that reads the same forwards and backwards, like
a mirror reflection! Examples: "racecar", "madam", "noon". When you flip them, they're
identical - like a symmetrical butterfly!

PALINDROME: A string that remains the same when reversed
- "radar" → reverse → "radar" ✓
- "hello" → reverse → "olleh" ✗
'''

# Write a function is_palindrome(s) that returns True if the string is a palindrome, otherwise False.

# APPROACH 1: Without user input (commented)
'''
def Is_palindrome(word):  # Function to check palindrome
    if word == word[::-1] :  # Compare original with reversed
        # [::-1] is slicing notation to reverse string
        return True  # Palindrome!
    else :
        return False  # Not a palindrome

print(Is_palindrome("althaf"))  # Output: False (althaf ≠ fahtla)
'''

# APPROACH 2: With user input and case-insensitive checking
def Is_palindrome(word):  # Function with case-insensitive check
    if word.lower() == word.lower()[::-1]:  # Convert to lowercase before comparing
        # .lower() makes comparison case-insensitive
        # "Radar" → "radar" == "radar" (reversed) → True
        # Without .lower(): "Radar" ≠ "radaR" (capital R) → False
        return True  # It's a palindrome!
    else :
        return False  # Not a palindrome

print(Is_palindrome(input("Enter the Word = ")))  # Get input and check
# Example: "Radar" → True (case-insensitive)
# Example: "Racecar" → True
# Example: "hello" → False






