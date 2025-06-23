# Write a Python function to generate a Fibonacci sequence up to a specified number of terms.

def Fibonacci_sequence(specified_number):
    a,b = 0,1
    print(f"Fibonacci sequence of up to {specified_number} are  = ",end = "")
    for i in range(specified_number):
        print(a,end = "," if i < specified_number-1 else "")
        a,b = b,a+b
user_input = int(input("Enter the Specified Number = "))
Fibonacci_sequence(user_input)
print(".",end = "")