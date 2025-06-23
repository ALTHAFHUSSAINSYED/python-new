'''
Write a program that reads a string and prints the first character of
the given string on N lines, where N is the length of the given
string.
Input
The input will be a single line containing a string.
Output
The output should be N lines, with each line containing a string
that is the first character of the given string. Here, N is the length
of the given string.
'''

word = input("Enter the Word = ")
length = len(word)
for i in range(length) :
    print((word[0])+"-"+str (i))

