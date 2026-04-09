"""
CONCEPT: Shallow vs Deep Copy Demonstration with Nested Lists
Practical demonstration showing how shallow and deep copies behave differently when modified.
Think of testing copy behavior to understand when changes propagate to originals.

ANALOGY: Shallow copy is like making a photocopy of a document with sticky notes -
the copy is new but the sticky notes (nested objects) are still attached to the original.
Deep copy is like rewriting everything from scratch - completely independent.

EXAMPLE OUTPUT:
Original: [[24,"RAF"],[True,32],[0,29],["Jack",False]]
Shallow modified: [[24,"KAF"],[True,32],[0,29],["Jack",False]]
Original also changed: [[24,"KAF"],[True,32],[0,29],["Jack",False]] ← AFFECTED!
Deep modified: [[24,"KAF"],[True,42],[0,29],["Jack",False]]
Original unchanged: [[24,"KAF"],[True,32],[0,29],["Jack",False]] ← SAFE!
"""

'''
Write a Python program to demonstrate the difference between shallow copy and deep copy
using the copy module.
Create a nested list and apply both shallow and deep copy.
Modify the original list and observe how each copy behaves.
'''
import copy  # Import copy module for shallow/deep copy functions

List = [[24,"RAF"],[True,32],[0,29],["Jack",False]]  # Original nested list (4 inner lists)
shallow = copy.copy(List)  # Create shallow copy (new outer list, shared inner lists)
print(f"Original List : {List}")
print(f"shallow copy List : {shallow}")  # Initially looks identical
shallow[0][1]= "KAF"  # Modify shallow copy: change "RAF" to "KAF" in first inner list
print(f"Modified shallow copy List : {shallow}")  # Shallow copy shows "KAF"
print(f"Modified shallow copy doesn't create copies,where it can modifies the original list")
print(f"Original List Modified as shallow list updated : {List}")  # ORIGINAL ALSO CHANGED! (inner lists are shared)

deep = copy.deepcopy(List)  # Create deep copy (clones everything recursively, fully independent)
print(f"Deep List : {deep}")  # Deep copy is independent clone
deep[1][1]= 42  # Modify deep copy: change 32 to 42 in second inner list
print(f"Original List : {List}")  # Original stays unchanged (no shared reference)
print(f"Modified Deep List : {deep}")  # Only deep copy has 42
print(f"Modifies Deep List created a new copy of modified list,without affecting the changes to the original list")
print(f"Original List is still same even after deep list modified : {List}")  # Original protected!

