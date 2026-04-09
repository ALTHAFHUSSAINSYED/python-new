'''
CONCEPT: Reversing a String
============================
ANALOGY: Think of reversing a string like reading a book backwards - start from the last
letter and move to the first. "HELLO" becomes "OLLEH" - like rewinding a tape!

String slicing [::-1] is Python's shortcut for reversing any sequence.
'''

# Write a function reverse_string(s) that returns the reversed string.

def reverse_string(String):  # Function to reverse and display string
    print(f"Reverse of String is : ",end ="")  # Print prefix without newline
    # end="" prevents print from adding newline, so next output continues on same line
    
    for char in String[::-1]:  # Loop through reversed string
        # [::-1] is slicing syntax: [start:stop:step]
        # step=-1 means go backwards (reverse)
        # Example: "HELLO"[::-1] → "OLLEH"
        print(char,end = "")  # Print each character without newline
        # Builds output character by character: O...L...L...E...H

reverse_string(input("Enter the String = "))  # Get input and reverse
# Example: Input "Python" → Output: "Reverse of String is : nohtyP"