'''
Write a program to print the sum of all the digits in the given number.
Input
The input will be a single line containing a positive integer.
Output
The output should be a single line containing the sum of the digits in
the given number.
'''
num = int(input("Enter the Number = "))
sum = 0
while num > 0:
    r = num % 10
    sum +=  r
    num = num // 10
print(sum)

num_2 =input("Enter the Number = ")
sum2 = 0
for digit in str(num_2) :
    sum2 += int(digit)
print(sum2)

