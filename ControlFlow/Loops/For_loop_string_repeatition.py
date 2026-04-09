'''
CONCEPT: String Character Iteration using For Loop
===================================================
ANALOGY: Think of a word like a train with carriages. Each letter is a carriage.
The for loop is like walking through the train, looking at each carriage one by one.

This program takes a word and prints each character on a separate line.

Two approaches shown:
1. While loop with index (commented) - manual iteration
2. For loop (active) - automatic iteration through each character
'''

word = input("Enter the Word = ")  # Take word input as string (e.g., "HELLO")

# APPROACH 1: While loop with manual indexing (commented out)
'''
count = 0  # Initialize counter at 0 (first index)
while count < len(word):  # Loop while count is less than word length
    print(word[count])  # Print character at index count
    count += 1  # Increment counter (move to next character)
'''

# APPROACH 2: For loop - simpler and more Pythonic!
for item in word:  # Loop through each character in word directly
    # 'item' automatically gets each character: 'H', 'E', 'L', 'L', 'O'
    print(item)  # Print current character

# Example: word = "HELLO"
# Output:
# H
# E
# L
# L
# O