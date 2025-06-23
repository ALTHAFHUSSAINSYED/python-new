'''
Write a program that reads a string and prints each character of the
given string on a new line.
Input
The input will be a single line containing a string.
Output
The output should be N lines, with each line containing a string
that is one of the characters of the given string. Here, N is the
length of the given string.
'''
word = input("Enter the input = ")
length = len(word)
count = 0
while count < length :
    print(word[count])
    count += 1