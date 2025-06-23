'''

# * Two operators in python

     * Equality operator ' == ' :- It is used to compare and check if the values of
                                   two variables are equal or not.

                                   Eg_1:- A = [23,22,34,24]
                                          B = [23,22,34,24]
                                          print(A == B)
                                          output :- True

'''

# Equality Operator :

A = [23,22,34,24]
B = [23,22,34,24]
print(A == B)
#output :- True

'''
     * Identity operator ' is ' :- It is used to check if the two variable refers the
                                   same object in memory or not. 'is' is not used to
                                   equality of values of the two variables.
                                   
                                   Eg_2:- A = [23,22,34,24]
                                          B = [23,22,34,24]
                                          print(A is B) 
                                          output :- False -> it compares the values not
                                                             not memory.
                                   
                                   Eg_3:- A = [23,22,34,24]
                                          B = A
                                          print(A is B) 
                                          output :- True -> Now it compares the memory,
                                                            hence it is true as 'B' 
                                                            refering to the memory of 'A'

'''
# Identity operator :

A = [23,22,34,24]
B = [23,22,34,24]
print(A is B)
#output :- False

A = [23,22,34,24]
B = A
print(B is A)
#output :- True