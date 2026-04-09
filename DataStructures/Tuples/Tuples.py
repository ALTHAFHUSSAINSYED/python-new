'''
CONCEPT: Tuples in Python
==========================
ANALOGY: Think of a tuple as a sealed envelope containing items - once sealed (created),
you CANNOT change what's inside. Unlike a list (which is like a bag you can add/remove
items from), tuples are IMMUTABLE (unchangeable).

Tuple = IMMUTABLE, ORDERED collection of elements
Defined using parentheses ()

WHY USE TUPLES?
- Faster than lists (Python can optimize them)
- Safe from accidental changes
- Can be used as dictionary keys (lists cannot)
- Protect important data from modification
'''

# CREATE A TUPLE - Basic syntax
A= (24,23,24,56,78)  # Tuple with integers (duplicates allowed!)
print(A)  # Output: (24, 23, 24, 56, 78)

# CREATING A TUPLE WITH DIFFERENT DATATYPES - Tuples are flexible!
A = (23, "Hello", True, False, [], {})  # Mixed types: int, string, bool, list, dict
print(A)  # Output: (23, 'Hello', True, False, [], {})

# ACCESSING TUPLE ELEMENTS - Three methods
# * Index -> Access individual elements by position (0, 1, 2...)
# * Slicing -> Access sub-part using [start:end]
# * Negative Index -> Access from end using negative numbers (-1, -2...)

'''
# PACKING - Assigning multiple values to tuple WITHOUT parentheses
# Python automatically packs values into tuple even without ()
# Example: A = 23, 4, 56, 72, 90 (no parentheses!)
#          print(A)
#          Output: (23, 4, 56, 72, 90) - Python adds parentheses automatically
'''

# PACKING DEMONSTRATION
A = 23, 4, "Althaf", True, False, [], {}  # Values assigned WITHOUT parentheses ()
print(A)  # Python automatically wraps in tuple
# Output: (23, 4, 'Althaf', True, False, [], {})
# Values are automatically packed into tuple format

'''
# UNPACKING - Extracting tuple elements into separate variables
# Number of variables MUST match number of elements!
# Example: A = (23, 4, 56, 72, 90)
#          b, c, d, e, f = A  # Each element assigned to a variable
#          print(b)  # 23
#          print(c)  # 4

# '*' OPERATOR - Stores multiple elements in single variable
# Example: b, c, *d, f = A
#          b gets first element (23)
#          c gets second element (4)
#          *d gets middle elements [56, 72] as a LIST
#          f gets last element (90)
'''

# UNPACKING DEMONSTRATION
A = (23,4,56,72,90)  # Tuple with 5 elements
b,c,d,e,f = A  # Unpack all 5 elements to 5 variables
print(b)  # 23 (first element)
print(c)  # 4 (second element)
print(d)  # 56 (third element)
print(e)  # 72 (fourth element)
print(f)  # 90 (fifth element)

# UNPACKING WITH '*' OPERATOR - Collect multiple elements
A = (23,4,56,72,90)  # Same tuple
b,c,*d,e = A  # b=first, c=second, *d=middle elements, e=last
print(b)  # 23 (first element)
print(c)  # 4 (second element)
print(d)  # [56, 72] - Multiple elements stored as LIST in variable 'd'
print(e)  # 90 (last element)

# CONVERTING TUPLE TO LIST USING '*' operator
A= (0,"Hello", 23, 4, 4.56, [], {}, True)  # Mixed-type tuple
*List, = A  # '*List,' unpacks all tuple elements into a list
print(List)  # [0, 'Hello', 23, 4, 4.56, [], {}, True] - Now it's a LIST!

# REGULAR LIST FOR COMPARISON
List1 = ["Hello", 23, 45, 24, True, False]  # Regular list using []
print(List1)  # ['Hello', 23, 45, 24, True, False]

# CREATING TUPLE FROM RANGE
sequence = tuple(range(7))  # range(7) generates 0,1,2,3,4,5,6 (7 excluded!)
print(sequence)  # (0, 1, 2, 3, 4, 5, 6) - Converted to tuple

'''
DIFFERENCE BETWEEN TUPLE AND LIST
==================================

TUPLE:
    * IMMUTABLE - Cannot change after creation (no append, remove, modify)
    * Initialized with () parentheses
    * FASTER execution than lists (Python optimizes memory)
    * Limited built-in functions (no sort, append, remove, etc.)
    * Syntax: My_tuple = tuple(List) - Convert list to tuple
    * Use case: Store data that should NEVER change (coordinates, database records)
          
LIST:
    * MUTABLE - Can add, remove, modify elements anytime
    * Initialized with [] square brackets
    * SLOWER execution than tuples (more flexible = more overhead)
    * Many built-in functions (append, remove, sort, pop, etc.)
    * Syntax: My_List = list(tuple) - Convert tuple to list
    * Use case: Store data that needs frequent changes (shopping cart, to-do list)
'''