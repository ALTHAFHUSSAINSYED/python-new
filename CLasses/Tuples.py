# Tuples :
'''

Tuple is an immutable and it is a ordered collection of elements
() -> we define tuple by square brackets

'''

# Create a tuple :
A= (24,23,24,56,78)
print(A)

# Creating a tuple with different datatypes :
A = (23, "Hello", True, False, [], {})
print(A)
# Accessing Tuple elements :
 # * Index -> with index we can access individual characters
 # * Slicing -> with slicing we can access sub-part of variable
 # * Negative Index -> with negative index we can access characters in reverse
'''
 # * Packing -> It is nothing but assigning multiple values into a tuples
 # * Python automatically packs the values in to tuple with out any parenthesis
 # * eg : -  A = 23,4,56,72,90 -> giving values with out parenthesis
             print(A)
             output :- (23,4,56,72,90)
             
'''
#Packing
A = 23, 4, "Althaf", True, False, [], {} #assigned values without parenthesis()
print(A)
#output :- (23, 4, 'Althaf', True, False, [], {}) values print within the parenthesis()
'''

 # * Unpacking -> It is nothing but extracting the elements into a separate variables
 # * No of elements must should be matched with no.of variables
 # * eg : - A = (23,4,56,72,90)
            (The no.of variables should match the no.of elements in a tuple) 
            -> b,c,d,e,f = A
            print(b)
            print(c)
            print(d)
            print(e)
            print(f)
            
 # * '*' - operator allow us for storing the multiple elements into a single variable
 # * eg : - A = (23,4,56,72,90)
            (we need to use symbol '*' beside the variable to store multiple elements
            of the tuple into a single new variable.)
            b,c,*d,f = A
'''
# Unpacking
A = (23,4,56,72,90)
b,c,d,e,f = A
print(b)
print(c)
print(d)
print(e)
print(f)

# Unpacking multiple elements into a single new variable by using "*" symbol beside new variable

A = (23,4,56,72,90)
b,c,*d,e = A
print(b)
print(c)
print(d) # -> in this specific variable  multiple tuple elements will be stored.
print(e)

A= (0,"Hello", 23, 4, 4.56, [], {}, True)
*List, = A
print(List)

List1 = ["Hello", 23, 45, 24, True, False]
print(List1)

sequence = tuple(range(7)) # for range and slicing last number will not print.
print(sequence)

'''
Difference b/w Tuple and List :

# * Tuple :
     * Tuple is Immutable
     * Tuple is initialized by ()
     * Execution of tuple is faster than List
     * Some of the built-in functions will not support by Tuple
     * My_tuple = tuple(List) -> tuple() -> built-in function in Python
          
# * List :
     * List is  Mutable 
     * List is initialized by []
     * Execution of List is bit slower than Tuple
     * Most of the built-in functions will support by List
     * My_List = list(tuple) -> list() -> built-in function in Python
'''