'''
CONCEPT: Find Numbers Divisible by Both 2 AND 3
ANALOGY: Finding numbers that fit BOTH criteria - like guests who are VIP AND gold members
Note: Divisible by both 2 and 3 = Divisible by 6
'''
'''
2.Write a Python program to print all numbers from 1 to N
that are divisible by both 2 and 3.
'''
num = int(input("Enter the Number = "))  # Get upper limit N
for i in range(1,num+1):  # Loop from 1 to N
    if i % 2 == 0 and i % 3 == 0 :  # Check divisible by BOTH 2 AND 3
        # i % 2 == 0: even number (divisible by 2)
        # i % 3 == 0: divisible by 3
        # Both conditions must be True (and operator)
        print(i,"Number is divisible by 2 and 3")
# Example: N=15 → outputs 6, 12 (both divisible by 2 and 3)
