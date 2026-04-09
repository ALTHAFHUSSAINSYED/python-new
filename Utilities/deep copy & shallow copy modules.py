"""
CONCEPT: Shallow Copy vs Deep Copy
Demonstrates the critical difference between shallow and deep copying nested objects.
Think of the difference between photocopying a folder (shallow) vs cloning everything inside (deep).

ANALOGY: Shallow copy is like copying a house address list - the list is new, but the addresses
point to the same houses. Change a house, both lists reflect it. Deep copy builds identical new
houses at new addresses - completely independent.

KEY INSIGHT:
- Shallow copy: New container, shared inner objects (changes affect both)
- Deep copy: New container, cloned inner objects (changes independent)
"""

# Shallow copy and Deep copy :

'''
The word copy is a pre-defined module in Python.

Module : - A module is just a single Python file (.py) that contains functions,
classes, or variables you can use.

Library : - A library is a collection of modules packaged together. Think of it as a
bigger toolbox that may include several modules.

Shallow copy : - A shallow copy creates a new object, but does not create copies of
nested objects inside it. Instead, it copies references to the original objects.
Think of it like duplicating the outer shell, but the inner contents are still shared.
Changes to nested objects in the copy will affect the original (and vice versa).

'''

# Eg of Shallow copy :

import copy  # Import copy module for shallow/deep copy functions

original_list = [[24,32],[28,44]] # Nested list (list containing lists)
shallow_list = copy.copy(original_list)  # Create shallow copy (new outer list, shared inner lists)
print(original_list)  # [[24, 32], [28, 44]]
print(shallow_list)  # [[24, 32], [28, 44]] (looks identical initially)
#output :
#[[24, 32], [84, 44]]
#[[24, 32], [84, 44]]

# modifying shallow_list :
shallow_list[1][0] = 84 #[1][0] = 28 → change 28 to 84 in inner list
# CRITICAL: Inner lists are SHARED between original and shallow copy!
print(original_list)    # [[24, 32], [84, 44]] ← BOTH CHANGED!
print(shallow_list)  # [[24, 32], [84, 44]] ← Shallow copy affects original!
#output :
#[[24, 32], [84, 44]]
#[[24, 32], [84, 44]]

'''
Deep Copy : A deep copy creates a completely independent copy of the object and all 
nested objects within it.
* No shared references — it's a full clone.
* Changes in the deep copy do not affect the original.
'''

import copy  # Already imported above (redundant but shown for clarity)

original = [[1, 2], [3, 4]]  # Nested list
deep = copy.deepcopy(original)  # Create DEEP copy (clones everything recursively)

#Modifying deep:
deep[0][0] = 99  # Change first inner list's first element from 1 to 99
print(original) # [[1, 2], [3, 4]] — original stays safe! (no shared reference)
print(deep)  # [[99, 2], [3, 4]] — only deep copy changed!

