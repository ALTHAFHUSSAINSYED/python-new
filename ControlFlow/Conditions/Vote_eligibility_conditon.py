'''
CONCEPT: Voting Eligibility Checker
====================================
ANALOGY: Like a bouncer at a club checking IDs. The legal voting age is 18.
If you're 18 or older, you're allowed in (eligible to vote). If younger, you can't enter yet.

Uses comparison operator (>=) to check if age meets minimum requirement.
'''

# Check if the age is eligible to vote or not
age = int(input("Enter the Age = "))  # Take user input and convert to integer
if age >= 18:  # Check if age is greater than or equal to 18 (legal voting age)
    print("You are eligible to cast your vote.")  # Age meets requirement
else:  # If age is less than 18
    print("sorry!You are not eligible to cast your vote.")  # Age doesn't meet requirement