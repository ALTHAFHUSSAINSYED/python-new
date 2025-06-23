# Write a function fibonacci(n) that prints the first n terms of the Fibonacci sequence.

#logic
'''
a = 0
b = 1
num = 5
for i in range(0,num):
    if a <= b :
        print(a+b)
        c = a+b
        a = b
        b = c
'''
import pdb
def fibonacci_series(n):
    pdb.set_trace()
    a,b =0,1
    print("Fibonacci series of",n,"terms are = ", end="")
    for i in range(n):
            print(a,end = "," if i < n-1 else "")
            a,b = b,a+b # tuple 2 varaibles a and b stores the values  b and a+b
                        #it means a = b and b = a+b.
fibonacci_series(int(input("Enter the Number = ")))

















