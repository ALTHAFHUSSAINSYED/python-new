'''
Q3. Count Words in a File
Write a Python program that:
Reads a text file sample.txt.
Counts the number of words in the file.
Prints the total word count.
'''

with open("sample.txt","r+") as file:
    print(file.read())
    file.seek(0)
    count = file.read().split()
    print(count)
    print(f"Total count of words of sample.txt file are =  {len(count)}")
