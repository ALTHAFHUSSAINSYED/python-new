'''
CONCEPT: Print Each Character on New Line
==========================================
ANALOGY: Think of this like unpacking a suitcase. You take out each item (character)
one by one and place it on a separate shelf (new line).

Problem: Write a program that reads a string and prints each character on a new line.

Input: Single string
Output: N lines (N = length of string), each with one character

Example: "HELLO"
Output:
H
E
L
L
O
'''

word = input("Enter the input = ")  # Take string input (e.g., "PYTHON")
length = len(word)  # Get length of string (e.g., len("PYTHON") = 6)
count = 0  # Initialize counter at 0 (index starts from 0)

while count < length:  # Loop while counter is less than string length
    # Continue until we've accessed every character (0 to length-1)
    print(word[count])  # Print character at current index position
    # word[0] = 'P', word[1] = 'Y', word[2] = 'T', word[3] = 'H', word[4] = 'O', word[5] = 'N'
    count += 1  # Increment counter by 1 (move to next character)
    # count += 1 is same as count = count + 1

# NOTE: This can be simplified using for loop:
# for char in word:
#     print(char)