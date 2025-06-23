'''
PolyMorphism :- Polymorphism means "many forms." In Python (and other OOP languages),
it allows objects of different classes to be treated as if they are of the same class
through a common interface. It enables the same function name or operator to behave
differently based on the context or the object calling it.

Types of Polymorphism in Python:

🔁 Method Overloading :
Compile-Time Polymorphism (a.k.a. Method Overloading)
Method Overloading means having multiple methods with the same name but different number
or type of parameters in the same class.
Python does not support method overloading natively like Java or C++..
You can achieve similar behavior using default arguments or *args.

🔁 Method Overriding :
Method Overriding happens when a child class defines a method that already exists
in the parent class, but gives it a different behavior.
Run-Time Polymorphism (a.k.a. Method Overriding)
Achieved through inheritance and overriding methods in derived classes.

'''
# 🔁 Method Overloading :
class Math:
    def add(self,a=0,b=0,c=0):
        return a+b+c
m = Math()
print(m.add(10,20))
print(m.add(20,40,60))
print(m.add(5))

# 🔁 Method Overloading :
class Person:
    def __init__(self, name="Unknown", age=0):
        self.name = name
        self.age = age
        print(f"Name: {self.name}, Age: {self.age}")

# Creating objects with different arguments
p1 = Person()                  # No arguments
p2 = Person("Alice")           # One argument
p3 = Person("Bob", 30) # Two arguments

# 🔁 Method Overloading :
class Area:
    def __init__(self, *args):
        if len(args) < 2:
            print("Need at least two values to calculate area.")
            return

        total_area = 0
        for i in range(0, len(args) - 1, 2):
            l = args[i]
            b = args[i + 1]
            total_area += l * b
        print(f"Total Combined Area (from {len(args)} values): {total_area}")
A1 = Area(4, 5)                   # 4*5 = 20
A2 = Area(2, 3, 4, 5)             # (2*3) + (4*5) = 6 + 20 = 26
A3 = Area(1, 2, 3, 4, 5, 6)       # (1*2)+(3*4)+(5*6) = 2+12+30 = 44
A4 = Area(10)                     # Not enough values → message
A5 = Area(*range(1, 21))          # 1*2 + 3*4 + ... + 19*20


class Employee:
    def __init__(self,**kwargs):
        self.name = kwargs.get('name','Karthik')
        self.id = kwargs.get('id',0)
        print(f"name : {self.name},Id : {self.id}")
e = Employee(name = "Ravi",id = 444)
e2 = Employee(name = "Karim",id = 345)

#🔁 Method Overriding :
class Animal:
    def sound(self):
        print("Some generic Animal Sound")
class Dog(Animal):
    def sound(self):
        print("Dog Barks ")
class Bird(Animal):
    def sound(self):
        print("Bird chirps")

A = [Dog(),Bird(),Animal()]
for animal in A:
    animal.sound()

'''
| Feature             | Method Overloading        | Method Overriding              |
|---------------------|---------------------------|--------------------------------|
| Where it occurs     | Same class                | Between parent and child class |
| Parameters          | Different                 | Same                           |
| Purpose             | Multiple versions of method | Change inherited behavior    |
| Python Support      | Not directly supported    | Fully supported                |
'''

#calling methods declared in parent class via sub class object.
class Animals:
    def speak(self):
        print("SHouting louder")
class Pig(Animals):
    def speak(self):
        super().speak()
        print("shouting like a pig screaming")







