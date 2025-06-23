# Write a function factorial(n) that returns the factorial of a given number n.
'''
num = int(input("Enter the Number ="))
factorial = 1
for i in range(num,0,-1):
   factorial = factorial *  i
print(f"{num}! factorial is {factorial}")
'''

def factorial(num):
    factor = 1
    for i in range(num,0,-1):
        factor = factor* i
    return f"{num}! factorial is = {factor}"
print(factorial(int(input("Enter the Number = "))))