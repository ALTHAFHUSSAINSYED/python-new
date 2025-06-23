# 2.Write a Python program to check if a number is prime.
'''
num = int(input("Enter the Number = "))
count = 0
for i in range(1,num+1):
    if num % i == 0:
        count += 1

if count == 2:
    print(num,"Is a Prime Number")
else :
    print(num,"Is not a Prime Number")
'''


def Is_prime_or_not(num):
    count = 0
    for i in range(1,num+1):
        if num % i == 0 :
            count += 1
    if count == 2 :
        return f"{num} Is Prime Number"
    else :
        return f"{num} Is not Prime Number"

user_input = int(input("Enter the Number = "))
print(Is_prime_or_not(user_input))


