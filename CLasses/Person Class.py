'''
1. Person Class:
Create a class Person with private attributes name and age.
Write setter methods set_name() and set_age() to set the values.
Write getter methods get_name() and get_age() to retrieve the values.
Demonstrate setting and getting values for the object.
'''

class Person:
    def __init__(self):
        self.__name = None
        self.__age = None
    def set_name(self,name):
        self.__name = name
    def set_age(self,age):
        self.__age = age
    def get_name(self):
        return f"Name = {self.__name}"
    def get_age(self):
        return f"Age = {self.__age}"

P1 = Person()
P1.set_name("Karthik")
P1.set_age(25)
print(P1.get_name())
print(P1.get_age())


