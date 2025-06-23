'''
A constructor in Python is a special method used to initialize the objects of
a class. It is automatically called when a new object of the class is created.

In Python, the constructor method is defined using the __init__() method inside the class.

class ClassName:
    def __init__(self, parameters):
        # initialization code

__init__ is a reserved method in Python.
It is called automatically when a class is instantiated.
self refers to the instance being created.

in Python there are two types of constructors:

1).Default Constructor : A default constructor is a constructor that does not accept
any arguments (except self). It is used when you don’t need to initialize values
during object creation, or you set values inside the class after object creation.

ex:

class Animal:
    def __init__(self):
        self.type = "Dog"
        print("Default constructor called")

a1 = Animal()
print(a1.type)

2).parameterized constructor : A parameterized constructor is a constructor that accepts
arguments to initialize class attributes at the time of object creation.

ex:

class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

c1 = Car("Toyota", 2020)
print(f"{c1.brand} - {c1.year}")

In Python, unlike some languages, you can’t define multiple constructors directly
(method overloading is not supported for __init__), but you can simulate multiple
constructors using default arguments or @classmethod.

Would you like to see how to simulate multiple constructors in Python?

Great! Since Python doesn't support constructor overloading directly (i.e. multiple __init__ methods), you can simulate multiple constructors in two main ways:

✅ Method 1: Using Default Arguments
You can give default values to parameters in the __init__ method.

Example:

class Book:
    def __init__(self, title="Unknown", author="Unknown"):
        self.title = title
        self.author = author

    def show(self):
        print(f"{self.title} by {self.author}")

# Different ways of creating objects
b1 = Book("1984", "George Orwell")
b2 = Book("The Alchemist")
b3 = Book()

b1.show()  # 1984 by George Orwell
b2.show()  # The Alchemist by Unknown
b3.show()  # Unknown by Unknown

✅ Method 2: Using @classmethod as Alternative Constructors
You can create multiple named constructors using class methods.

Example:

class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    @classmethod
    def from_string(cls, student_str):
        name, grade = student_str.split("-")
        return cls(name, grade)

# Standard constructor
s1 = Student("Alice", "A")

# Alternative constructor using class method
s2 = Student.from_string("Bob-B")

print(s1.name, s1.grade)  # Alice A
print(s2.name, s2.grade)  # Bob B


'''

