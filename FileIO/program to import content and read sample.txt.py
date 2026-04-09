'''
CONCEPT: Reading Files in Python
=================================
ANALOGY: Think of reading a file like opening and reading a book:
- open("sample.txt", "r") = Opening the book to read
- file.read() = Reading all pages at once
- "r" mode = Read-only mode (can't modify the book)

This program demonstrates:
- Opening a file for reading
- Reading entire file content
- Printing content to console
- Automatic file closing with 'with' statement
'''

'''
 Q2. Read a File
Write a Python program that:
Opens the sample.txt file created in Q1.
Reads the contents of the file.
Prints the contents on the console.
'''

with open("sample.txt","r") as file:  # Open file in read mode using context manager
    # "r" = read mode (default mode, file must exist or raises FileNotFoundError)
    # with statement ensures file is automatically closed after block
    # ANALOGY: Opening book and ensuring it's closed when finished
    
    print(file.read())  # Read entire file content and print to console
    # read() returns all text in file as single string
    # ANALOGY: Reading entire book from cover to cover in one go
# File automatically closed here (no need for file.close())
