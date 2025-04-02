'''
9.Required Number
Write a program that reads a number N and checks if the number
N is between 50 and 100 or if the first digit of N is equal to 7.
Input
The input will be a single line containing an integer representing
N .
Output
The output should be a single line containing a boolean. True should
be printed if the number N is between 50 and 100 or if the first
digit of N is equal to 7, otherwise False should be printed.

num = int(input("Enter the Number = "))
if num in range(50,100) :
    print(num,"in range")
else:
    print(num,"not in range")
'''
num = int(input("Enter the Number = "))
print( 50 <= num <= 100 or str(num)[0] =="7")