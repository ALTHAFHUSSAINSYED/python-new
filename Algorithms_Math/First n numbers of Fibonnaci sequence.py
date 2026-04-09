'''
CONCEPT: Generate First N Fibonacci Numbers
ANALOGY: Rabbit population - each generation = sum of previous two
Formula: F(n) = F(n-1) + F(n-2), starts with 0, 1
'''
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



def Fibonacci_series(n):  # Function to generate n Fibonacci numbers
    a = 0  # First Fibonacci number
    b = 1  # Second Fibonacci number
    print(f"Fibonacci series of first {n} terms are = ",end = " ")
    for i in range(n):  # Loop n times
        print(a,end = "," if i < n-1 else " ")  # Print with comma separator
        a,b = b, a+b  # Update: a becomes b, b becomes a+b (tuple assignment)
        # Next number = sum of current two
user_input = int(input("Enter the Nth term = "))
Fibonacci_series(user_input)
# Example: n=7 → 0,1,1,2,3,5,8
