'''
Q4. Append Data to a File
Write a Python program to:
Open sample.txt in append mode.
Add the line:
This line is added using append mode.
Then read and display the updated content of the file.
'''

with open("sample.txt","a+") as file:
    file.write("This line is added using append mode.")
    file.seek(0)
    print(file.read())