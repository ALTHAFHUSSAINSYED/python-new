'''
11.Solid Right Angled Triangle
Given an integer number (N) as input. Write a program to print the
right-angled triangular pattern of N lines using an asterisk(*)
character.
Input
The first line of input will contain a positive integer.
Output
The output should be N lines with an asterisk(*) character printing in
a right-angled triangular pattern.
Note: There is a space after each asterisk(*) character.


num = int(input("Enter the number = "))
count = 0
while count < num :
    print("* " * count)
    count += 1
'''

n = int(input("Enter the number = "))
for i in range(n+1) :
    print(" *" * i)