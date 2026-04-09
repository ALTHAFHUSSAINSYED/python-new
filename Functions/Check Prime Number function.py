'''
CONCEPT: Prime Number Checker with Debugging
=============================================
ANALOGY: A prime number is like a VIP number that can only be divided evenly by 1 and
itself. It's exclusive! Examples: 2, 3, 5, 7, 11 (only 2 factors each).
Non-prime: 6 has factors 1, 2, 3, 6 (more than 2 factors).

PRIME DEFINITION: A number with EXACTLY 2 factors (1 and itself)
- 1 is NOT prime (only 1 factor)
- 2 IS prime (factors: 1, 2)
- 6 is NOT prime (factors: 1, 2, 3, 6)

pdb module: Python Debugger for step-by-step code execution
'''

# Write a function is_prime(n) that returns True if n is a prime number.

import pdb  # Import Python debugger module

def is_prime(n):  # Function to check if n is prime
    pdb.set_trace()  # DEBUGGING: Pauses execution here, allows step-by-step inspection
    # When this line runs, you can inspect variables and execute line-by-line
    # Commands: n (next), c (continue), q (quit), p variable_name (print variable)
    
    count = 0  # Initialize factor counter
    
    for i in range(1,n+1):  # Loop from 1 to n (inclusive)
        if n % i == 0 :  # Check if i is a factor (n divides evenly by i)
            # n % i == 0 means i divides n with no remainder
            # Example: 6 % 2 = 0, so 2 is a factor of 6
            count += 1  # Increment factor count
            
    if count == 2:  # Prime numbers have EXACTLY 2 factors (1 and itself)
        return True  # It's prime!
    else:  # More or fewer than 2 factors
        return False  # Not prime

print(is_prime(int(input("Enter the Number = "))))  # Get input, check, display result
# Example: Input 7 → factors: 1, 7 (count=2) → Output: True
# Example: Input 6 → factors: 1, 2, 3, 6 (count=4) → Output: False

