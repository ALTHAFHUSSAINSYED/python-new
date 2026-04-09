'''
CONCEPT: Counting Words in a File
==================================
ANALOGY: Think of word counting like counting people in a room:
- Read file = Looking at everyone in room
- split() = Separating each person individually
- len() = Counting total number of people

Word counting process:
1. Read entire file content
2. Split text into words (by whitespace)
3. Count number of words in resulting list

Common use cases:
- Document analysis
- Word limit checking
- Text statistics
- Content validation
'''

'''
Q3. Count Words in a File
Write a Python program that:
Reads a text file sample.txt.
Counts the number of words in the file.
Prints the total word count.
'''

with open("sample.txt","r+") as file:  # Open file in read+write mode
    # "r+" = read and write (file must exist)
    # ANALOGY: Opening document you can both read and modify
    
    print(file.read())  # Read and print entire file content (first time)
    # Displays the text in file
    # Cursor now at end of file after read()
    
    file.seek(0)  # Move cursor back to beginning for second read
    # Must reset cursor position to read again
    # ANALOGY: Returning to start of document to re-read
    
    count = file.read().split()  # Read file again, split into words
    # file.read() returns entire text as string
    # split() breaks text into list of words (splits on whitespace: spaces, tabs, newlines)
    # ANALOGY: Separating sentence "Hello World Python" into ["Hello", "World", "Python"]
    
    print(count)  # Print list of all words
    # Shows: ['word1', 'word2', 'word3', ...]
    # ANALOGY: Displaying list of all people in room
    
    print(f"Total count of words of sample.txt file are =  {len(count)}")
    # len(count) returns number of items in list = word count
    # ANALOGY: Counting number of people in list
    # Example: If count = ['Hello', 'World', 'Python'], len(count) = 3
