'''
9. Required Number
==================
CONCEPT: Conditional Logic with Range Checking and String Indexing
ANALOGY: This is like a security check - either you have a valid ticket (number 50-100)
OR you have a VIP pass (starts with digit 7). Either condition gets you in!

Problem:
Write a program that reads a number N and checks if the number
N is between 50 and 100 OR if the first digit of N is equal to 7.

Input: Single integer representing N
Output: Boolean (True/False)
- True: if number is between 50 and 100 OR first digit is 7
- False: otherwise

Example: 75 → True (in range 50-100), 750 → True (starts with 7), 25 → False

# Old approach (commented out - only checks range, not first digit):
num = int(input("Enter the Number = "))
if num in range(50,100) :
    print(num,"in range")
else:
    print(num,"not in range")
'''

num = int(input("Enter the Number = "))  # Take user input and convert to integer
print(50 <= num <= 100 or str(num)[0] == "7")  # Check: (is num between 50-100) OR (first digit is 7)
# Breakdown: 50 <= num <= 100 checks range, str(num)[0] converts num to string and gets first character