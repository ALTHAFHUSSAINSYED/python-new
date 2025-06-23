# 6.Write a Python function to find the factorial of a number.



def factorial_func(number):
    print(f"Factorial of {number}! are = ",end = " ")
    f = 1
    for i in range(number,0,-1):
        print(i,end ="x" if i > 1 else "=")
        f = f * i
    print(f,end = " ")
user_input = int(input("Enter the Number = "))
factorial_func(user_input)







