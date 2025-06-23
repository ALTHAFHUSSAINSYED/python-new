'''
Write a program that reads a number n and prints the average of N numbers from 1.
Input
The input will be a single line containing an integer representing N .
Output
The output should be a single line containing a float that is the
average of N numbers from 1.
'''

num = int(input("Enter the Number = "))
count = 0
for i in range(1,num+1) :
    print(i)
    count += i
print("Average = ",count/num)