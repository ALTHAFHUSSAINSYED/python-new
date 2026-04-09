'''
CONCEPT: Factorial Calculation with Visual Output
==================================================
ANALOGY: Think of factorial like a countdown multiplication - multiplying all numbers
from N down to 1. This function shows the multiplication process visually!

FACTORIAL DEFINITION: n! = n × (n-1) × (n-2) × ... × 2 × 1
Examples: 5! = 5 × 4 × 3 × 2 × 1 = 120
         4! = 4 × 3 × 2 × 1 = 24
'''

# 6.Write a Python function to find the factorial of a number.



def factorial_func(number):  # Function to calculate factorial with visual display
    print(f"Factorial of {number}! are = ",end = " ")  # Header (end=" " keeps on same line)
    f = 1  # Initialize factorial result to 1 (multiplicative identity)
    
    for i in range(number,0,-1):  # Countdown from number to 1
        # range(5, 0, -1) → generates 5, 4, 3, 2, 1
        print(i,end ="x" if i > 1 else "=")  # Print number with "x" or "=" separator
        # If i > 1: print "x" (e.g., "5x4x3x2x1=")
        # If i == 1: print "=" (last number before result)
        f = f * i  # Multiply running product by current number
        # Example: f = 1 → 1*5=5 → 5*4=20 → 20*3=60 → 60*2=120 → 120*1=120
        
    print(f,end = " ")  # Display final factorial result
    # Example output for 5: Factorial of 5! are = 5x4x3x2x1=120
    
user_input = int(input("Enter the Number = "))  # Get number from user
factorial_func(user_input)  # Calculate and display factorial
# Example: Input 5 → Output: Factorial of 5! are = 5x4x3x2x1=120







