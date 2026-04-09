'''
CONCEPT: Reversing a List using Slicing
========================================
ANALOGY: Think of reversing like playing a video backward - the last frame becomes first,
second-to-last becomes second, and so on until the first frame becomes last.

Python List Slicing Syntax: List[start:stop:step]
- [::-1] means: start=beginning, stop=end, step=-1 (go backward)
- This creates a reversed copy without modifying original list
'''

# Write a Python program to reverse a list using a loop
List = ["Althaf", 22, 3.14, 22/7, True, []]  # Create list with mixed types

for item in List[::-1]:  # Loop through reversed list using slice notation [::-1]
    # [::-1] creates reversed copy: last element first, first element last
    # Example: [1,2,3][::-1] → [3,2,1]
    print(item)  # Print each item in reverse order

# Alternative methods (not shown but commonly used):
# 1. List.reverse() - modifies list in-place
# 2. reversed(List) - returns iterator
# 3. list(reversed(List)) - creates new reversed list
