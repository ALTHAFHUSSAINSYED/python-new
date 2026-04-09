'''
CONCEPT: Sum of User-Input Numbers
ANALOGY: Adding items to shopping cart - enter each price and get total
'''
# sum of given numbers as input
no_of_no_s = int(input("Enter the limit = "))  # How many numbers to add
sum = 0  # Sum accumulator
count = 0  # Counter for iterations
while count < no_of_no_s :  # Loop N times
    n = int(input("Enter the number = "))  # Get each number
    sum = sum + n  # Add to running total
    count = count +1  # Increment counter

print("sum of the given input is ",sum,count)  # Display total and count
# Example: limit=3, inputs=[5,10,15] → sum=30, count=3
