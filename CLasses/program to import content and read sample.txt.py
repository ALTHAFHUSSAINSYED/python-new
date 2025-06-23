'''
 Q2. Read a File
Write a Python program that:
Opens the sample.txt file created in Q1.
Reads the contents of the file.
Prints the contents on the console.
'''

with open("sample.txt","r") as file:
    print(file.read())
