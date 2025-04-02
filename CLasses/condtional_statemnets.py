'''
1.Sum of The Digits - 2
Given an integer between 0 and 1000, write a program to print the sum of its digits.
Input
The first line of input will contain an integer.
Output
The first line of output should be the sum of the digits.
x
'''
num = (input("Enter the Number = "))
one_digit_num = len(num)
two_digit_num = len(num)
three_digit_num =len(num)
if one_digit_num == 1:
    print(num)
elif two_digit_num == 2 :
    print(int(num[0])+int(num[1]))
elif three_digit_num == 3 :
    print(int(num[0])+int(num[1])+int(num[2]))
else :
    print(int(num[0])+int(num[1])+int(num[2])+int(num[3]))



