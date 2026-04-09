"""
CONCEPT: Substring Pattern Generator
Prints progressively longer substrings starting from the beginning of a word.
Think of revealing a word letter-by-letter, like a guessing game.

ANALOGY: Like watching text appear one character at a time on a typing animation -
"p", then "py", then "pyt", then "pyth", then "pytho", finally "python".

EXAMPLE: Input "hello" → Output:
h
he
hel
hell
hello
"""

'''
# ORIGINAL APPROACH using while loop (commented out)
#Write a Program to print a substrings in expected pattern of N rows where N is the length of String.
word = 'python'
count = 1
while count <= len(word) :
    print(word[:count])  # Slice from start to count: word[:1]="p", word[:2]="py", etc.
    count += 1
'''

# REFACTORED APPROACH using for loop
word1 = input("Enter the Word = ")  # Get word from user (e.g., "python" has length 6)
for item in range(1,len(word1)+1):  # Loop from 1 to length+1: 1,2,3,4,5,6
    print(word1[:item])  # Slice and print: word1[:1]="p", word1[:2]="py", word1[:3]="pyt", etc.