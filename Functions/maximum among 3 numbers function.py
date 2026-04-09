'''
CONCEPT: Finding Maximum Among Three Numbers
=============================================
ANALOGY: Like a competition with 3 contestants - you need to find the winner (highest number).
max() function automatically picks the largest, like a referee selecting the champion!

This demonstrates validation, debugging, and using *args with max().
'''

# Write a function find_max(a, b, c) that returns the largest among the three numbers.

# APPROACH 1: Simple max() function (commented)
'''
a = int(input("Enter the number = "))
b = int(input("Enter the number = "))
c = int(input("Enter the number = "))
print(min(a,b,c))  # Note: This finds MINIMUM, not maximum!



def maximum(a,b,c): # among three individual numbers
    result = max(a,b,c)  # max() returns largest of the three
    return f"Maximum number among the three numbers is = {result}"
a = int(input("Enter the number = "))
b = int(input("Enter the number = "))
c = int(input("Enter the number = "))
print(maximum(a,b,c))  # Example: 5, 12, 3 → Output: 12

'''

import pdb  # Import Python debugger

def maximums(*numbers):  # *numbers accepts variable arguments (but we want exactly 3)
    pdb.set_trace()  # DEBUGGING: Pause here for step-by-step inspection
    # You can examine 'numbers' variable and step through logic
    
    if len(numbers) != 3 :  # Validation: Check if exactly 3 numbers provided
        return "maximum three inputs are required"  # Error message if not 3 numbers
    
    result = max(numbers)  # max() finds largest in the tuple/list
    # Example: max((5, 12, 3)) → 12
    return f"Maximum number among the three numbers is = {result}"

user_input = input("Enter the Numbers = ")  # Get space-separated numbers
# Example: "5 12 3"

numbers = list(map(int,user_input.split()))  # Convert string to list of integers
# "5 12 3" → ["5", "12", "3"] → [5, 12, 3]

print(maximums(*numbers))  # *numbers unpacks list as separate arguments
# maximums(*[5, 12, 3]) → maximums(5, 12, 3)
# Output: "Maximum number among the three numbers is = 12"







