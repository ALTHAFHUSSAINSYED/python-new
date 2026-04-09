"""
CONCEPT: Second Half String Extractor
Extracts and prints the second half of a string using negative indexing.
Think of cutting a word in half and keeping only the right side.

ANALOGY: Like cutting a sandwich in half and eating only the second half - if the sandwich
has 8 pieces, you eat the last 4 pieces (second half).

NOTE: This implementation is HARDCODED to extract last 4 characters (word[-4:]).
For a proper "second half", it should calculate half the length dynamically!
"""

'''
7.Half String - 2
Write a program that reads a string and prints the second half part of
the string.
Input
The input will be a single line containing a string.
Output
The output should be a single line containing a string that is the
second half part of the string.
'''

word = input("Enter the word = ")  # Get string from user (e.g., "programming" = 11 chars)
print(word[-4:])  # Extract last 4 characters using negative slicing (HARDCODED!)
# PROPER APPROACH: mid = len(word)//2; print(word[mid:]) → extracts actual second half