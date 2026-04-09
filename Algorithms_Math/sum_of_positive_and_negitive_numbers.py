'''
CONCEPT: Separate Sums of Positive and Negative Numbers
ANALOGY: Income vs Expenses - track money coming in and going out separately
'''
# Sum of positive and negative numbers
num_of_nums = int(input("Enter the limit = "))  # How many pairs to input
sum1 = 0  # Sum of positive numbers (income)
sum2 = 0  # Sum of negative numbers (expenses)
count = 0  # Counter for iterations
while count < num_of_nums :  # Loop N times
    n1 = int(input("Enter the positive numbers = "))  # Get positive number
    n2 = int(input("Enter the Negative numbers = "))  # Get negative number
    sum1 = sum1 + n1  # Add to positive sum
    sum2 = sum2 + n2  # Add to negative sum
    count = count + 1  # Increment counter

print("Sum of Positive numbers are =",sum1)  # Total income
print("Sum of the Negative numbers are =",sum2)  # Total expenses
print("Sum of Positive and Negative numbers are = ",sum1,sum2,"=",sum1+sum2)  # Net balance
# Example: positives=[10,20], negatives=[-5,-3] → sum1=30, sum2=-8, total=22
