'''
CONCEPT: Factorial Function
============================
ANALOGY: Factorial is like a countdown multiplication - if you have 5!, you multiply
5 × 4 × 3 × 2 × 1 = 120. Think of it as stacking boxes: 5 boxes, then 4, then 3...

Factorial (n!) = n × (n-1) × (n-2) × ... × 2 × 1
Example: 5! = 5 × 4 × 3 × 2 × 1 = 120
'''

# Write a function factorial(n) that returns the factorial of a given number n.

# APPROACH 1: Basic loop (commented)
'''
num = int(input("Enter the Number ="))  # Get number from user
factorial = 1  # Initialize result to 1 (multiplying by 1 doesn't change value)
for i in range(num,0,-1):  # Loop from num down to 1 (backwards)
   # range(5, 0, -1) → 5, 4, 3, 2, 1
   factorial = factorial *  i  # Multiply: 1*5=5, 5*4=20, 20*3=60, 60*2=120, 120*1=120
print(f"{num}! factorial is {factorial}")
'''

# APPROACH 2: Function-based factorial calculator
def factorial(num):  # Function that takes a number and returns its factorial
    factor = 1  # Initialize result variable
    for i in range(num,0,-1):  # Loop backwards from num to 1
        # range(num, 0, -1) generates: num, num-1, ..., 2, 1
        factor = factor* i  # Multiply current result by i
        # Example for num=5: 1*5=5, 5*4=20, 20*3=60, 60*2=120, 120*1=120
    return f"{num}! factorial is = {factor}"  # Return formatted result string

print(factorial(int(input("Enter the Number = "))))  # Get input, calculate, display
# Example: Input 5 → Output: "5! factorial is = 120"