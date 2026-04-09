'''
CONCEPT: Functions - Reusable Code Blocks
==========================================
ANALOGY: Think of a function as a recipe card - you write it once, then use it many times.
Instead of writing the same cooking steps repeatedly, you just say "follow recipe #5"!

Functions help avoid code repetition and make programs organized.
'''

# BASIC FUNCTION (commented) - Returns sum of two numbers
'''
def sum_num(a,b):  # Function definition with parameters a and b
    sum = a+b  # Calculate sum
    return sum  # Return result to caller
print(sum_num(2,3))  # Function call with arguments 2 and 3 → Output: 5
'''



# FUNCTION WITHOUT RETURN (commented) - Uses print instead
'''
def adder(a,b):  # Function definition
    C = sum([a,b])  # sum() adds list elements: [10,20] → 30
    print(C)  # Prints result directly
adder(10,20)  # Output: 30


def adder(a,b):  # Same function redefined
    C = sum([a,b])  # Calculate sum
    print(C)  # Print inside function
 
print(adder(2,5))  # Prints result TWICE!
# First: C prints inside function → 7
# Second: print(adder...) prints return value → None
# Functions without 'return' statement return None by default

def summ(args):  # Function that takes a list
    x = 0  # Initialize variable (not used effectively)
    for x in args:  # Loop through list elements
        print(x)  # Print each element individually
summ([10,20,30,40])  # Output: 10  20  30  40 (on separate lines)

def greeting(msg = 'Evening'):  # Function with DEFAULT PARAMETER
    print(f"Hello {msg}")  # f-string formats message
    print("welcome")  # Always prints welcome
greeting()  # No argument → uses default 'Evening'
# Output: Hello Evening
#         welcome
'''
