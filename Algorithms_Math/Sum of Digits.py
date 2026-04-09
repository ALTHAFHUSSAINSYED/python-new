'''
CONCEPT: Sum of Digits in a Number
===================================
ANALOGY: Think of summing digits like counting money in different pockets:
- Number 456 = Having $400, $50, $6 in separate pockets
- Sum of digits = Total money = 4 + 5 + 6 = 15

Two Approaches Demonstrated:
1. Mathematical approach: Use modulo (%) and integer division (//)
2. String approach: Convert to string and iterate characters

Algorithm (Mathematical):
1. Extract last digit using num % 10
2. Add digit to sum
3. Remove last digit using num // 10
4. Repeat until no digits left
'''

'''
Write a program to print the sum of all the digits in the given number.
Input
The input will be a single line containing a positive integer.
Output
The output should be a single line containing the sum of the digits in
the given number.
'''

# APPROACH 1: Mathematical Method (Modulo and Integer Division)
num = int(input("Enter the Number = "))  # Get number from user (e.g., 456)
sum = 0  # Initialize sum to 0
# ANALOGY: Empty wallet to collect money from pockets

while num > 0:  # Continue until all digits extracted
    # ANALOGY: Keep going while there's money left to count
    
    r = num % 10  # Extract last digit (remainder when divided by 10)
    # Example: 456 % 10 = 6 (last digit)
    # ANALOGY: Taking money from rightmost pocket
    
    sum +=  r  # Add digit to sum
    # ANALOGY: Adding money to wallet
    
    num = num // 10  # Remove last digit (integer division by 10)
    # Example: 456 // 10 = 45 (digits shift right, last one removed)
    # ANALOGY: Emptying pocket we just counted
    
# Example: 456 → Extract 6, sum=6, num=45
#          45  → Extract 5, sum=11, num=4
#          4   → Extract 4, sum=15, num=0
#          Stop (num=0)

print(sum)  # Print total sum (15)
# ANALOGY: Announcing total money collected

# APPROACH 2: String Method (Convert to string and iterate)
num_2 =input("Enter the Number = ")  # Get number as STRING (not converting to int)
# Stays as string: "456"
sum2 = 0  # Initialize second sum

for digit in str(num_2) :  # Iterate through each character in string
    # str(num_2) ensures it's string (already is in this case)
    # Loop: digit = '4', then '5', then '6'
    # ANALOGY: Looking at each bill individually
    
    sum2 += int(digit)  # Convert character to integer and add to sum
    # int('4') = 4, int('5') = 5, int('6') = 6
    # ANALOGY: Reading value on each bill and adding to total
    
print(sum2)  # Print total sum (15)

# Comparison:
# Approach 1 (Math): More efficient, works with integer operations
# Approach 2 (String): Easier to understand, works with string iteration
# Both give same result: 4 + 5 + 6 = 15

