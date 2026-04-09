'''
CONCEPT: Equality vs Identity Operators in Python
==================================================
ANALOGY: Imagine two people wearing identical shirts (same design, color, size):
- Equality (==) asks: "Do they LOOK the same?" → YES (same values)
- Identity (is) asks: "Are they the SAME PERSON?" → NO (different people/memory locations)

But if one person points to the other and says "this is me", then:
- Identity (is) would be TRUE (same reference/memory location)

# * Two Important Operators in Python

     * Equality operator ' == ' → It is used to compare and check if the VALUES of
                                   two variables are equal or not (content comparison).

                                   Eg_1: A = [23, 22, 34, 24]
                                         B = [23, 22, 34, 24]
                                         print(A == B)
                                         output: True (values are identical)

'''

# Equality Operator (==) - Compares VALUES
A = [23, 22, 34, 24]  # Create list A with values
B = [23, 22, 34, 24]  # Create separate list B with SAME values (but different memory location)
print(A == B)  # Compare VALUES: True (both lists have same content)
# output: True (because [23,22,34,24] == [23,22,34,24])

'''
     * Identity operator ' is ' → It is used to check if the two variables refer to the
                                   SAME OBJECT in memory or not. 'is' is NOT used to check
                                   equality of values of the two variables.
                                   
                                   Eg_2: A = [23, 22, 34, 24]
                                         B = [23, 22, 34, 24]
                                         print(A is B) 
                                         output: False → it compares memory locations, not values.
                                                        A and B are two different objects in memory.
                                   
                                   Eg_3: A = [23, 22, 34, 24]
                                         B = A
                                         print(A is B) 
                                         output: True → Now B points to the SAME memory location as A,
                                                       hence it is True. 'B' is just another name
                                                       (reference) to 'A'.

'''
# Identity operator (is) - Compares MEMORY LOCATIONS

A = [23, 22, 34, 24]  # Create list A at memory address (e.g., 0x1234)
B = [23, 22, 34, 24]  # Create NEW list B at DIFFERENT memory address (e.g., 0x5678)
print(A is B)  # Compare MEMORY: False (A and B are at different locations)
# output: False (two separate objects in memory, even though values are same)

A = [23, 22, 34, 24]  # Create list A at memory address (e.g., 0x1234)
B = A  # B now POINTS to the SAME memory address as A (no new list created)
print(B is A)  # Compare MEMORY: True (B and A reference the same object)
# output: True (B and A are the SAME object in memory - changing one changes both!)