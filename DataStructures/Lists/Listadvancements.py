'''
CONCEPT: Advanced List Operations in Python
============================================
ANALOGY: Lists are like versatile toolboxes - they have many hidden features beyond
just storing items. This file explores advanced techniques like nested lists, slicing
assignments, membership testing, comparisons, and list comprehensions.

Think of nested lists as boxes within boxes (like Russian dolls), and list comprehensions
as efficient assembly lines that build lists automatically.
'''

# List slicing and advanced operations demonstration

# NESTED LIST - Lists containing other lists
# (These examples are commented out for reference)
# l1 = [2,4,6,8,10,12,14]  # Original list
# l1[4] = [5,True]  # Replace element at index 4 with a list [5, True]
# l1 becomes: [2, 4, 6, 8, [5, True], 12, 14]
# print(l1[4][1])  # Access nested list: l1[4] is [5, True], then [1] gets True

# l2 = [2,4,6,8,10,12,14]  # Original list
# l2[0] = 5  # Replace first element (index 0) with 5
# print(l2)  # [5, 4, 6, 8, 10, 12, 14]

# l3 = [2,4,6,8,10,12,14]  # Original list
# l3[-4:-2] =[5,8,9]  # Replace slice [-4:-2] (elements 8,10) with [5,8,9]
# l3[-4:-2] refers to indices 3 and 4 (8 and 10)
# print(l3)  # [2, 4, 6, 5, 8, 9, 12, 14] - replaced 2 elements with 3 elements

# APPEND using slice assignment
# l4 = [2,10,14,18,22]  # Original list
# l4[5:5] = [6,8]  # Insert [6,8] at position 5 (after end) - like append()
# [5:5] means "between index 5 and 5" (at the end)
# print(l4)  # [2, 10, 14, 18, 22, 6, 8]
# print(l4.index(8))  # Find index of first occurrence of 8 (returns 6)

# l5 = [2,10,14,18,22]  # Original list
# l5[3:0:-1] = [6,8] # ERROR: attempt to assign sequence of size 2 to extended slice of size 3
# l5[3:0:-1] is a slice from index 3 to 0 going backwards → [18, 14, 10] (3 elements)
# Trying to assign 2 elements [6,8] to 3-element slice causes error
# l5[3:0:-1] = [6,8,4] # CORRECT: 3 elements match slice size
# print(l5)

# MEMBERSHIP TESTING
# in, not in operators check if element exists in list
l1 = [[1,2],3]  # List with nested list: [[1,2], 3]
l1+[4]  # Creates new list [[[1,2],3,4]] but doesn't modify l1 (+ creates new list)
l1.extend([5,6,7])  # Modifies l1 in-place: adds elements to end
# l1 becomes: [[1,2], 3, 5, 6, 7]
print(l1)  # [[1,2], 3, 5, 6, 7]
print([1,2] in l1)  # Check if [1,2] exists as element in l1 → True

# LIST COMPARISON - compares element by element lexicographically
l1 = [2]  # Single element list
l2 = [1,3,2,4]  # Multi-element list
l3 = [1,2,1]  # Multi-element list
print(l2>l1)  # False because l2[0]=1 < l1[0]=2 (compares first elements)
#in list comparision will be done by comparing individual element
#l1 > l2 > l3 -> l1 has a starting number 2,where as other two lists l2 and l3 has 1
#So,l1 has greatest than l2 and l3

print(l3.count(1))  # Count occurrences of 1 in l3 → 2 (1 appears twice)

l2.reverse()  # Reverse l2 in-place: [4, 2, 3, 1]
print(l2)  # [4, 2, 3, 1]

l2.sort(reverse=True)  # Sort l2 in descending order
print(l2)  # [4, 3, 2, 1]


# LIST COMPREHENSION - Efficient way to create lists using one line
L2 = [x for x in 'abcd*Efgh' if x.isalpha() ]  # Filter alphabetic characters only
# Iterates through each character x in string 'abcd*Efgh'
# if x.isalpha() checks if x is a letter (not symbol)
# Creates list of only letters: ['a', 'b', 'c', 'd', 'E', 'f', 'g', 'h']
print(L2)  # ['a', 'b', 'c', 'd', 'E', 'f', 'g', 'h'] - '*' excluded

# NESTED LIST EXAMPLE - Shopping list with prices
L5 = [["potato",'1kg',40],['Tomato','1kg',50],['carrot','1kg',60],['cucumber','1kg',60]]
# Each inner list: [item_name, quantity, price]
print(L5[2][0],L5[2][2])  # Access 3rd item (index 2): carrot's name and price
# L5[2] → ['carrot', '1kg', 60]
# L5[2][0] → 'carrot' (item name)
# L5[2][2] → 60 (price)
# Output: carrot 60

