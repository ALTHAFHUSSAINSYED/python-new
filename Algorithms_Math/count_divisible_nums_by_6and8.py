'''
CONCEPT: Count Numbers Divisible by Both 6 AND 8
ANALOGY: Counting items with BOTH labels - must satisfy both conditions
Note: Divisible by both 6 and 8 = Divisible by LCM(6,8) = 24
'''
'''
Write a Python program to count the numbers in a given range
that are divisible by both 6 and 8.
'''
num = int(input("Enter the Number = "))  # Get upper limit N
count = 0  # Initialize counter
for i in range(1,num+1) :  # Loop from 1 to N
    if i % 6 == 0 and i % 8 == 0 :  # Check divisible by BOTH 6 AND 8
        # i % 6 == 0: divisible by 6
        # i % 8 == 0: divisible by 8
        # Both must be true → divisible by 24 (LCM)
        print(i,"Number is divisible by 6 and 8 ")
        count += 1  # Increment counter
print("Total count of divisible numbers b/w 1 to N by 6 and 8 is =",count)
# Example: N=50 → outputs 24, 48 → count=2