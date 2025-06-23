'''
Write a Python program to demonstrate the difference between shallow copy and deep copy
using the copy module.
Create a nested list and apply both shallow and deep copy.
Modify the original list and observe how each copy behaves.
'''
import copy

List = [[24,"RAF"],[True,32],[0,29],["Jack",False]]
shallow = copy.copy(List)
print(f"Original List : {List}")
print(f"shallow copy List : {shallow}")
shallow[0][1]= "KAF"
print(f"Modified shallow copy List : {shallow}")
print(f"Modified shallow copy doesn't create copies,where it can modifies the original list")
print(f"Original List Modified as shallow list updated : {List}")
deep = copy.deepcopy(List)
print(f"Deep List : {deep}")
deep[1][1]= 42
print(f"Original List : {List}")
print(f"Modified Deep List : {deep}")
print(f"Modifies Deep List created a new copy of modified list,without affecting the changes to the original list")
print(f"Original List is still same even after deep list modified : {List}")

