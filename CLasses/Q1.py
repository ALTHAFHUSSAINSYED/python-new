'''
Q1. Write to a File
Write a Python program to:
Create a text file named sample.txt.
Write the following lines to the file:
Hello World!
Welcome to file handling in Python.
'''

import os
cwd = os.getcwd()
file_path = os.path.join(cwd,"sample.txt")
with open(file_path,"w+") as file:
    file.write("Hello World!\nWelcome to file handling in Python.")
    file.seek(0)
    print(file.read())