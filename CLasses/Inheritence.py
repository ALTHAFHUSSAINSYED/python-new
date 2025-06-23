'''
Inheritance is a core concept of object-oriented programming (OOP) that allows
one class (called a child class or derived class) to inherit the attributes and
methods of another class (called a parent class or base class).

This promotes code reuse, hierarchical classification, and makes your code more
modular and maintainable.

📚 Types of Inheritance in Python:

Type:
Single Inheritance :	A child class inherits from one parent class
Multiple Inheritance :	A child class inherits from more than one parent class
Multilevel Inheritance : A class inherits from a child class which in turn inherits
                         from another class
Hierarchical Inheritance : Multiple child classes inherit from a single parent class
Hybrid Inheritance : Combination of two or more types above

'''

class Parent:
    def habits(self):
        print("cooking")
class child(Parent):
    def learning(self):
        print("Learning from Parent")

Child = child()
Child.habits() # main class method is derived by sub class.
Child.learning()
