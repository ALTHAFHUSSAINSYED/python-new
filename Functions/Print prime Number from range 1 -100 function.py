'''
CONCEPT: Prime Number Generator Function
=========================================
ANALOGY: Think of this like a "number filter" - it checks every number from 1 to N
and only keeps the ones that pass the "prime test" (divisible by exactly 2 numbers: 1 and itself).

A prime number has EXACTLY 2 divisors: 1 and the number itself.
Examples: 2, 3, 5, 7, 11, 13...
NOT prime: 1 (only 1 divisor), 4 (divisors: 1,2,4), 6 (divisors: 1,2,3,6)
'''

#write a function program to print prime numbers from range 1 to 100.
#Write a function find_primes(start, end) that returns a list of prime numbers between start and end.

def print_prime_num(num):  # Function to find all primes from 1 to num
     prime = []  # Empty list to store prime numbers
     print(f"The prime Numbers b/w 1 - {num} are : ", end="")  # Header message
     
     for n in range(1,num+1):  # Check every number from 1 to num (inclusive)
          count = 0  # Counter for number of divisors
          
          for i in range(1,n+1):  # Test divisibility by all numbers from 1 to n
               if n % i == 0:  # If i divides n evenly (remainder is 0)
                  count += 1  # It's a divisor, increment count
                  # Example: For n=6, divisors are 1,2,3,6 (count=4)
                  # Example: For n=7, divisors are 1,7 (count=2)
                  
          if count == 2:  # If EXACTLY 2 divisors, it's prime
               prime.append(n)  # Add to prime list
               # Prime has only 1 and itself as divisors
               
     print(prime)  # Display all prime numbers found
     
print_prime_num(int(input("Enter the Number = ")))  # Get upper limit from user
# Example input: 20
# Output: The prime Numbers b/w 1 - 20 are : [2, 3, 5, 7, 11, 13, 17, 19]


