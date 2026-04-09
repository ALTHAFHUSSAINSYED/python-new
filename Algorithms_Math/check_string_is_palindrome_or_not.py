'''
CONCEPT: String Palindrome Checker
ANALOGY: "RACECAR" reads same forwards/backwards like "RACECAR"
Preprocessing: lowercase + remove spaces for accurate comparison
'''
# Write a Python program to check if a string is a palindrome.

String = input("Enter the input = ").lower().replace(" ","")  # Get input, lowercase, remove spaces
# .lower() = converts to lowercase ("Hello" → "hello")
# .replace(" ","") = removes spaces ("race car" → "racecar")
print(String)  # Show processed string

palindrome = String[::-1]  # Reverse string using slicing [::-1]
# [::-1] means start:stop:step=-1 (reverse direction)
# "racecar"[::-1] = "racecar"
print(palindrome)  # Show reversed string

if String == palindrome :  # Compare original with reversed
    print(String,"is a palindrome ")  # Same = palindrome
else :
    print(String,"is not a palindrome ")  # Different = not palindrome
# Example: "Race Car" → "racecar" = "racecar" ✓

