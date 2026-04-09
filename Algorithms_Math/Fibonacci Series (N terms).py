'''
CONCEPT: Fibonacci Sequence Generator
======================================
ANALOGY: Think of Fibonacci like rabbit population growth:
- Start with 1 pair of baby rabbits
- Each month, every adult pair produces 1 new baby pair
- Babies become adults after 1 month
- Sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21...
- Each number = sum of previous two numbers

Fibonacci Formula:
F(0) = 0
F(1) = 1
F(n) = F(n-1) + F(n-2)

Real-world applications:
- Nature patterns (sunflower seeds, pinecones)
- Financial market analysis
- Computer algorithms
- Art and architecture (golden ratio)
'''

# Write a function fibonacci(n) that prints the first n terms of the Fibonacci sequence.

#logic
'''
a = 0  # First Fibonacci number
b = 1  # Second Fibonacci number
num = 5  # How many terms to generate
# ANALOGY: Starting with 0 adult pairs and 1 baby pair

for i in range(0,num):  # Loop to generate terms
    if a <= b :
        print(a+b)  # Print next Fibonacci number
        c = a+b  # Store sum in temporary variable
        # ANALOGY: New baby pairs born = previous adults + current adults
        a = b  # Old second becomes new first
        b = c  # Sum becomes new second
        # ANALOGY: Babies grow into adults, new babies born
'''

import pdb  # Import Python debugger module

def fibonacci_series(n):  # Function to generate n Fibonacci numbers
    # ANALOGY: Rabbit breeding calculator for n months
    
    pdb.set_trace()  # Debugger breakpoint (pauses execution for debugging)
    # Used for step-by-step code inspection
    
    a,b =0,1  # Initialize first two Fibonacci numbers
    # Tuple unpacking: a=0 (F0), b=1 (F1)
    # ANALOGY: Starting conditions - 0 adult pairs, 1 baby pair
    
    print("Fibonacci series of",n,"terms are = ", end="")  # Print header
    # end="" prevents newline, keeps output on same line
    
    for i in range(n):  # Loop n times to generate n terms
        # ANALOGY: Simulating n months of rabbit breeding
        
            print(a,end = "," if i < n-1 else "")  # Print current term
            # Conditional end: comma between numbers, nothing after last
            # ANALOGY: Printing rabbit count each month
            
            a,b = b,a+b  # Update for next iteration (tuple swap)
            # tuple 2 variables a and b stores the values  b and a+b
            # it means a = b and b = a+b
            # ANALOGY: 
            # - a becomes b (last month's babies are now adults)
            # - b becomes a+b (new total = old adults + new babies)
            
# Example execution:
# n=5: Iteration by iteration
# i=0: a=0, b=1 → print 0 → a,b = 1,1
# i=1: a=1, b=1 → print 1 → a,b = 1,2
# i=2: a=1, b=2 → print 1 → a,b = 2,3
# i=3: a=2, b=3 → print 2 → a,b = 3,5
# i=4: a=3, b=5 → print 3 → a,b = 5,8
# Output: 0,1,1,2,3

fibonacci_series(int(input("Enter the Number = ")))  # Get n from user and generate series
# ANALOGY: Ask "How many months to simulate?" and show rabbit population

















