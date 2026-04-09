'''
Q1. Write to a File
===================
CONCEPT: File Handling - Creating and Writing to Files
ANALOGY: Think of a file like a notebook. Just like you open a notebook, write something,
and read it back, Python can open files, write data, and read the content.

Task: Write a Python program to:
- Create a text file named sample.txt
- Write the following lines to the file:
  Hello World!
  Welcome to file handling in Python.
'''

import os  # Import os module for operating system related functionality
cwd = os.getcwd()  # Get Current Working Directory (where the Python script is running from)
file_path = os.path.join(cwd, "sample.txt")  # Join directory path with filename to create full file path
with open(file_path, "w+") as file:  # Open file in w+ mode (write and read, creates if doesn't exist)
    file.write("Hello World!\nWelcome to file handling in Python.")  # Write text to file (\n creates new line)
    file.seek(0)  # Move file cursor to beginning (position 0) to read from start
    print(file.read())  # Read entire file content and print it to console