'''
1.Write a Python program to find the sum of all even numbers from 1 to a given number N
(inclusive).
'''
num = int(input("Enter the Number = "))
sum =0
for i in range(1,num+1):
    if i % 2 == 0 :
        print(i,"is an even numbers")
        sum +=i
print("Total sum of even number b/w 1 to N is = ",sum)
