'''
CONCEPT: Prime Number Checker
==============================
ANALOGY: Think of prime numbers like VIP guests at a party:
- Prime number = Person who can ONLY be divided into groups of 1 or themselves
- Example: 7 is prime (can only be divided by 1 and 7)
- Example: 6 is NOT prime (can be divided by 1, 2, 3, and 6)

Prime Number Definition:
- A number greater than 1
- Has exactly 2 divisors: 1 and itself
- Cannot be formed by multiplying two smaller numbers

Algorithm:
1. Count how many numbers divide evenly into given number
2. If count equals 2 (only 1 and itself), it's prime
3. Otherwise, not prime
'''

# 2.Write a Python program to check if a number is prime.
'''
num = int(input("Enter the Number = "))  # Get number from user
count = 0  # Initialize divisor counter
# ANALOGY: Counter for how many people can split the number evenly

for i in range(1,num+1):  # Loop from 1 to num (inclusive)
    if num % i == 0:  # Check if i divides num evenly (no remainder)
        count += 1  # Increment counter for each divisor found
        # ANALOGY: Adding 1 for each person who can divide number evenly

if count == 2:  # Prime has exactly 2 divisors (1 and itself)
    print(num,"Is a Prime Number")  # 2 divisors = Prime
    # ANALOGY: VIP guest (exclusive club of 2 members)
else :
    print(num,"Is not a Prime Number")  # More than 2 divisors = Not prime
    # ANALOGY: Regular guest (can be divided into multiple groups)
'''


def Is_prime_or_not(num):  # Function to check if number is prime
    # ANALOGY: Security guard checking if guest is VIP
    
    count = 0  # Initialize divisor counter
    for i in range(1,num+1):  # Check all numbers from 1 to num
        if num % i == 0 :  # If i divides num evenly
            count += 1  # Count this divisor
            # ANALOGY: Counting how many keys fit this lock
            
    if count == 2 :  # Exactly 2 divisors means prime
        return f"{num} Is Prime Number"  # Return success message
        # Only divisible by 1 and itself
    else :
        return f"{num} Is not Prime Number"  # Return failure message
        # Divisible by other numbers too

user_input = int(input("Enter the Number = "))  # Get number from user
# ANALOGY: Guest arriving at VIP checkpoint

print(Is_prime_or_not(user_input))  # Check and print result
# ANALOGY: Announcing if guest is VIP or regular

# Examples:
# 7 → divisors: 1, 7 → count=2 → Prime ✓
# 6 → divisors: 1, 2, 3, 6 → count=4 → Not Prime ✗
# 1 → divisors: 1 → count=1 → Not Prime (by definition, primes > 1)


