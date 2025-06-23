# Write a Python program to create a list and print all its elements.
'''
List = ["Althaf",24,2.34,True,False,"apple"]
print(List)

#Creating a List with user_input elements only strings
List = input("Enter the elements separated by space: ").split()
print(List)

'''
#Creating a List with user_input elements only strings with Limiter to print elements
elements = input("Enter exactly 3 elements separated by space: ").split()[:3]
print(elements)





