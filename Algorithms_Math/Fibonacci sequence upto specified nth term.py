'''
CONCEPT: Fibonacci Sequence Generator (N Terms)
ANALOGY: Building tower where each block = sum of two blocks below
Sequence: 0,1,1,2,3,5,8,13... (each = sum of previous two)
'''
# Write a Python function to generate a Fibonacci sequence up to a specified number of terms.

def Fibonacci_sequence(specified_number):  # Generate Fibonacci up to N terms
    a,b = 0,1  # Initialize first two numbers
    print(f"Fibonacci sequence of up to {specified_number} are  = ",end = "")
    for i in range(specified_number):  # Loop N times
        print(a,end = "," if i < specified_number-1 else "")  # Print with comma
        a,b = b,a+b  # Tuple swap: a=b, b=a+b (simultaneous assignment)
user_input = int(input("Enter the Specified Number = "))
Fibonacci_sequence(user_input)
print(".",end = "")  # Ending period