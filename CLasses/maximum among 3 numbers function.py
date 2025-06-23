# Write a function find_max(a, b, c) that returns the largest among the three numbers.
'''
a = int(input("Enter the number = "))
b = int(input("Enter the number = "))
c = int(input("Enter the number = "))
print(min(a,b,c))



def maximum(a,b,c): # among three individual numbers
    result = max(a,b,c)
    return f"Maximum number among the three numbers is = {result}"
a = int(input("Enter the number = "))
b = int(input("Enter the number = "))
c = int(input("Enter the number = "))
print(maximum(a,b,c))

'''

import pdb

def maximums(*numbers):
    pdb.set_trace() # to debug code line by line
    if len(numbers) != 3 :
        return "maximum three inputs are required"
    result = max(numbers)
    return f"Maximum number among the three numbers is = {result}"
user_input = input("Enter the Numbers = ")
numbers = list(map(int,user_input.split()))
print(maximums(*numbers))







