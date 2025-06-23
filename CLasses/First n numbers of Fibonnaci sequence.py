# Write a function to generate the first n numbers in the Fibonacci sequence.
# logic of fibonacci series.
'''
n =int(input("Enter the Number = "))
a = 0
b = 1
for i in range(n):
    print(a,end = "")
    if i < n-1 :
        print(",",end = "")
    else :
        print(" ")
    a,b = b, a+b
'''



def Fibonacci_series(n):
    a = 0
    b = 1
    print(f"Fibonacci series of first {n} terms are = ",end = " ")
    for i in range(n):
        print(a,end = "," if i < n-1 else " ")
        a,b = b, a+b
user_input = int(input("Enter the Nth term = "))
Fibonacci_series(user_input)
