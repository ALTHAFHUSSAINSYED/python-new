'''
CONCEPT: Sets in Python
========================
ANALOGY: Think of a set as a bag of unique marbles - you can't have two identical marbles,
and they're jumbled (unordered). If you try to add a duplicate, it's automatically rejected!

SET CHARACTERISTICS:
* UNORDERED - No specific order (can't access by index like set[0])
* NO DUPLICATES - Every element must be UNIQUE
* MUTABLE - Can add/remove elements from set
* Elements are IMMUTABLE - Can't change individual elements (can't do set[0] = 31)
* Cannot contain mutable types like lists (but can contain tuples)
* Frozen set = immutable version of set

SYNTAX: Use curly braces {} with comma-separated values
Example: Set = {'Ram', 2, 1, True, 0}
         Note: True equals 1, so Python keeps only one!
         
Empty set: Set = set() (NOT {} which creates empty dict!)
'''

# ADD A SINGLE VALUE TO EXISTING SET
Set = {24, 2, 32, 44, 0}  # Original set with 5 elements
Set.add(29)  # add() takes only ONE argument - adds single value
print(Set)  # {0, 2, 24, 29, 32, 44} - Note: unordered and 29 is added

# ADD MULTIPLE VALUES TO EXISTING SET
Set1 = {32,46,78,29}  # Original set
Set1.update([78,30,35,24])  # update() adds multiple values from list
# Note: 78 already exists, so duplicate is ignored
print(Set1)  # {32, 35, 24, 46, 78, 29, 30} - 78 not duplicated

# REMOVE VALUE FROM EXISTING SET
Set2 = {21,89,72,84,20}  # Original set
Set2.discard(89)  # discard() removes value (not index!) - no error if value doesn't exist
print(Set2)  # {72, 20, 21, 84} - 89 removed

# ATTEMPTING TO MODIFY ELEMENT (THIS WILL FAIL!)
Set2 = {21,89,72,84,20}  # Reset set
# Set2[0] = 31  # ❌ ERROR! Cannot access/modify by index - sets have no order!
# print(Set2)  # This line is commented because it would crash the program
'''
Set2[0] = 31  # This causes TypeError: 'set' object does not support item assignment
print(Set2)   # Elements inside set are immutable - cannot change individual elements
'''

# ========== SET OPERATIONS ==========
'''
Three main set operations (like math Venn diagrams):
1. UNION (|) - Combine two sets, remove duplicates (A ∪ B)
2. INTERSECTION (&) - Find common elements only (A ∩ B)
3. DIFFERENCE (-) - Subtract one set from another (A - B)
'''

# UNION SETS - Combine and remove duplicates
set1 = {1,2,3,4,5}  # First set
set2 ={4,5,6,7,8}  # Second set (4 and 5 are duplicates)
union = set1 | set2  # | operator combines sets and removes duplicates
print(union)  # {1, 2, 3, 4, 5, 6, 7, 8} - All unique elements from both sets
# Output: {1, 2, 3, 4, 5, 6, 7, 8}

# INTERSECTION SETS - Find common elements
set3 = {1,2,3,4,5}  # First set
set4 = {4,5,6,7,8}  # Second set
intersect = set3 & set4  # & operator finds elements present in BOTH sets
print(intersect)  # {4, 5} - Only elements that appear in both sets
# Output: {4, 5}

# DIFFERENCE SETS - Subtract one set from another
set5 = {1,2,3,4,5,6,7}  # Larger set
set6 = {6,7}  # Smaller set to subtract
difference = set5 - set6  # - operator removes elements of set6 from set5
print(difference)  # {1, 2, 3, 4, 5} - set5 elements minus common elements
# Output: {1, 2, 3, 4, 5}

# ========== SET COMPARISON METHODS ==========
'''
Three comparison methods for analyzing set relationships:
1. .issubset() - Checks if ALL elements of calling set exist in other set
   🔹 Subset asks: "Am I fully contained in the other set?"
   
2. .issuperset() - Checks if calling set contains ALL elements of other set
   📦 Superset asks: "Do I fully contain the other set?"
   
3. .isdisjoint() - Checks if sets have NO common elements at all
   ⚡ Asks: "Do we have zero elements in common?"
'''

# ISSUBSET() - Check if one set is contained in another
set7 = {1,2,3,"a","b"}  # Superset (larger set)
set8 = {2,"a","c"}  # Subset candidate
is_subset = set8.issubset(set7)  # Does set7 contain ALL elements of set8?
print(is_subset)  # False - "c" from set8 is not in set7
# Output: False -> "c" is missing from superset

# ISSUPERSET() - Check if one set contains another completely
set9 = {2,3,4,"x","z"}  # Superset candidate
set10 = {"x","z",5}  # Subset candidate
is_superset = set9.issuperset(set10)  # Does set9 contain ALL elements of set10?
print(is_superset)  # False - 5 from set10 is not in set9
# Output: False -> 5 is missing from superset

# ISDISJOINT() - Check if sets have NO common elements
set11 = {1,"a","c"}  # First set
set12 = {"b","f",2}  # Second set
is_disjoint = set12.isdisjoint(set11)  # Do these sets share ANY elements?
print(is_disjoint)  # True - No common elements between sets
# Output: True -> Completely separate sets with zero overlap

