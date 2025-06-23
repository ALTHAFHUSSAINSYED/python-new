'''
Write a Python program to count the numbers in a given range
that are divisible by both 6 and 8.
'''
num = int(input("Enter the Number = "))
count = 0
for i in range(1,num+1) :
    if i % 6 == 0 and i % 8 == 0 :
        print(i,"Number is divisible by 6 and 8 ")
        count += 1
print("Total count of divisible numbers b/w 1 to N by 6 and 8 is =",count)