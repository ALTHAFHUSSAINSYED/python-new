'''
CONCEPT: Sum of Even Numbers in Range
======================================
ANALOGY: Think like collecting only even-numbered lottery tickets:
- Range 1 to N = All lottery tickets
- Even numbers = Tickets with even numbers (2, 4, 6, 8...)
- Sum = Total value of collected even tickets

Even Number: Divisible by 2 with no remainder (i % 2 == 0)
Examples: 2, 4, 6, 8, 10...

Algorithm:
1. Loop through all numbers from 1 to N
2. Check if number is even (% 2 == 0)
3. If even, add to running sum
4. Display total sum
'''

'''
1.Write a Python program to find the sum of all even numbers from 1 to a given number N
(inclusive).
'''
num = int(input("Enter the Number = "))  # Get upper limit N from user
sum =0  # Initialize sum to zero
# ANALOGY: Empty container to collect even number values

for i in range(1,num+1):  # Loop from 1 to N (inclusive)
    # range(1, num+1) generates: 1, 2, 3, ..., num
    # ANALOGY: Checking each lottery ticket from 1 to N
    
    if i % 2 == 0 :  # Check if number is even
        # % 2 gives remainder when divided by 2
        # Even numbers have remainder 0
        # ANALOGY: Checking if ticket number is even
        
        print(i,"is an even numbers")  # Display even number found
        sum +=i  # Add even number to sum (sum = sum + i)
        # ANALOGY: Adding ticket value to collection
        
print("Total sum of even number b/w 1 to N is = ",sum)  # Display total

# Example: N=10
# Even numbers: 2, 4, 6, 8, 10
# Sum = 2+4+6+8+10 = 30
