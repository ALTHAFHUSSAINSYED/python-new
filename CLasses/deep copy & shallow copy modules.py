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

import copy

original_list = [[24,32],[28,44]] # Nested list
shallow_list = copy.copy(original_list)
print(original_list)
print(shallow_list)
#output :
#[[24, 32], [84, 44]]
#[[24, 32], [84, 44]]

# modifying shallow_list :
shallow_list[1][0] = 84 #[1][0] = 28 #shallow does not create copies,but will affect the
print(original_list)    #orignal_list also
print(shallow_list)
#output :
#[[24, 32], [84, 44]]
#[[24, 32], [84, 44]]

'''
Deep Copy : A deep copy creates a completely independent copy of the object and all 
nested objects within it.
* No shared references — it's a full clone.
*Changes in the deep copy do not affect the original.
'''

import copy

original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)

#Modifying deep:
deep[0][0] = 99
print(original) # [[1, 2], [3, 4]] — original stays safe!
print(deep)

