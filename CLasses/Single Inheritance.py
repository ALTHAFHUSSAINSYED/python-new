'''
Create a base class Animal with a private attribute name and a method speak().
Create a derived class Dog that inherits from Animal and adds a method bark().
Demonstrate how the Dog class can access speak() from Animal.
'''

class Animal:
    def __init__(self,name):
        self.__name = name
    def get_name(self):
        return self.__name
    def speak(self):
        return f"Animals will speak as barking"
class Dog(Animal):
    def bark(self):
        return f" {self.get_name()} is barking"

dog = Dog("Snoopy")

print(dog.speak())
print(dog.bark())
