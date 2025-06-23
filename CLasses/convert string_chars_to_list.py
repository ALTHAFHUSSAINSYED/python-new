# Write a Python program to convert a string into a list of its characters.
''''
user_input = input("Enter the String = ")
List = list(user_input)
print(List)
'''

user_input = input ("Enter the String = ")
List = []
for i in user_input :
    List.append(i)
print(List)