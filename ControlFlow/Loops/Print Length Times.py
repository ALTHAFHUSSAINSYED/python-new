'''
CONCEPT: Print First Character N Times (N = String Length)
===========================================================
ANALOGY: Think of this like taking a group photo where everyone holds up the
same sign. If there are 5 people (length=5), you take 5 photos, each with the
same sign but numbered 0-4.

Problem: Read a string and print the first character N times on N lines,
where N is the length of the given string.

Input: Single string
Output: N lines, each showing first character + iteration number

Example: "HELLO" (length=5)
Output:
H-0
H-1
H-2
H-3
H-4
'''

word = input("Enter the Word = ")  # Take word input as string (e.g., "PYTHON")
length = len(word)  # Get length of word (e.g., len("PYTHON") = 6)

for i in range(length):  # Loop from 0 to length-1
    # range(length) generates: 0, 1, 2, ..., length-1
    print((word[0]) + "-" + str(i))  # Print: first character + "-" + iteration number
    # word[0] gets first character (index 0)
    # str(i) converts integer i to string for concatenation
    # Example: "P-0", "P-1", "P-2", "P-3", "P-4", "P-5"

