'''
2.Write a Python program to print all numbers from 1 to N
that are divisible by both 2 and 3.
'''
num = int(input("Enter the Number = "))
for i in range(1,num+1):
    if i % 2 == 0 and i % 3 == 0 :
        print(i,"Number is divisible by 2 and 3")
