'''
CONCEPT: Lists - Mutable Ordered Collections
=============================================
ANALOGY: Think of a list like a row of lockers:
- Each locker has a number (index): 0, 1, 2, 3...
- You can store different items in each locker (mixed data types)
- You can change what's in any locker (mutable)
- You can add more lockers (append)
- You can sort the lockers (sort)

Lists in Python:
* List is a mutable object and ordered collection
* Can store different data types together (string, float, integer, boolean, etc.)
* Created with square brackets []
* Syntax: List = ['Althaf', 24, 4.16, False]
'''

# Example List Program (commented - demonstrates basic operations)
'''
List = [" Althaf ", 24, 4.16, False]  # Mixed data types in one list
print(f"Items of List are = {List} ")  # Display entire list

print("printing only one value with the help of index in List =", List[0])  # Access first element (index 0)
List[-1] = True  # Modify last element using negative indexing (-1 = last item)
print("Modifying the boolean value in list = ", List)  # Show modified list

# Adding New values to List by using append method
List = [" Althaf ", 24, 4.16, False]
List.append(True)  # Adds True to the end of list
print(List)  # Output: [" Althaf ", 24, 4.16, False, True]

# Sorting the elements in ascending or descending order by sort() method
# Note: sort() works only with same data types (all integers/floats OR all strings)
List = ["ALTHAF", "RAHUL", "ravi", "Rajesh"]  # String list
list = [12, 89, 23, 2.18, 3.0, 24, 24]  # Number list

# list.sort() → Sorts in ascending order (default)
list.sort(reverse=True)  # → Sorts in descending order (highest to lowest)
List.sort()  # Sorts strings alphabetically (uppercase comes before lowercase!)
print(List)  # Output: ['ALTHAF', 'RAHUL', 'Rajesh', 'ravi']
print(list)  # Output: [89, 24, 24, 23, 12, 3.0, 2.18]
'''

lists = [12, 89, 23, 3, 24, 24]  # Create list of integers
print(lists.sort())  # BUG: sort() returns None (modifies list in-place, doesn't return anything)
# Correct way: lists.sort() then print(lists)

'''
lists.reverse()  # Reverse the order of list (last becomes first)
print(lists.pop())  # Remove and return last element (if no index given, default is last)
print(lists)  # Display list after pop (last element removed)'''
lists.reverse()  # Reverse the order of list (last becomes first)
print(lists.pop())  # Remove and return last element (if no index given, default is last)
print(lists)  # Display list after pop (last element removed)
'''

# List concatenation and repetition
List = ["ALTHAF", "RAHUL", "ravi", "Rajesh"]  # String list
lists = [12, 89, 23, 2.18, 3.0, 24, 24]  # Number list
print(lists + List)  # Concatenate (join) two lists → [12, 89, 23, ..., 'ALTHAF', 'RAHUL', ...]
print((lists + List) * 2)  # Repeat concatenated list 2 times (duplicates all elements)

# List items loop printing
List = ["ALTHAF", "RAHUL", "ravi", "Rajesh"]
for i in List + lists:  # Loop through concatenated list
    print(i)  # Print each element on new line
'''