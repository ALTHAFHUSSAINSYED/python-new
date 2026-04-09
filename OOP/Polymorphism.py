'''
CONCEPT: Polymorphism - "Many Forms" of the Same Interface
===========================================================
ANALOGY: Think of polymorphism like a universal remote control:
- "Power" button works on TV, stereo, AC (same button name, different actions)
- Each device responds to "Power" in its own way
- You use ONE interface (button) for MANY forms (different behaviors)

Real-world examples:
- draw() method: Circle draws circle, Square draws square (same name, different shapes)
- + operator: 5+3=8 (addition), "Hi"+"!"->"Hi!" (concatenation) - SAME symbol, different meaning!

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
ANALOGY: Like a calculator add() button that works with 2 or 3 numbers

🔁 Method Overriding :
Method Overriding happens when a child class defines a method that already exists
in the parent class, but gives it a different behavior.
Run-Time Polymorphism (a.k.a. Method Overriding)
Achieved through inheritance and overriding methods in derived classes.
ANALOGY: Child learns parent's recipe but adds own twist to make it unique

'''
# 🔁 Method Overloading (simulated with default arguments):
class Math:  # Class demonstrating method overloading simulation
    def add(self,a=0,b=0,c=0):  # ONE method handles multiple scenarios
        # Default values allow calling with 1, 2, or 3 arguments
        return a+b+c  # Returns sum of provided numbers
        # ANALOGY: Calculator that accepts 1, 2, or 3 numbers flexibly
        
m = Math()  # Create Math object
print(m.add(10,20))  # Call with 2 args: 10+20+0 = 30
print(m.add(20,40,60))  # Call with 3 args: 20+40+60 = 120
print(m.add(5))  # Call with 1 arg: 5+0+0 = 5
# SAME method name, DIFFERENT number of arguments - polymorphic behavior!

# 🔁 Method Overloading (with default arguments in __init__):
class Person:  # Class with flexible constructor
    def __init__(self, name="Unknown", age=0):  # Default values for parameters
        self.name = name  # Set name (use default if not provided)
        self.age = age  # Set age (use default if not provided)
        print(f"Name: {self.name}, Age: {self.age}")
        # ANALOGY: Form that auto-fills default values if you leave fields blank

# Creating objects with different arguments
p1 = Person()  # No arguments - uses both defaults
# Output: Name: Unknown, Age: 0
p2 = Person("Alice")  # One argument - name="Alice", age=0 (default)
# Output: Name: Alice, Age: 0
p3 = Person("Bob", 30)  # Two arguments - both provided
# Output: Name: Bob, Age: 30
# SAME constructor, DIFFERENT number of arguments - polymorphic creation!

# 🔁 Method Overloading (with *args for variable arguments):
class Area:  # Class calculating area from variable number of dimensions
    def __init__(self, *args):  # *args collects all arguments into tuple
        if len(args) < 2:  # Need at least 2 values (length, width)
            print("Need at least two values to calculate area.")
            return

        total_area = 0  # Accumulator for total area
        for i in range(0, len(args) - 1, 2):  # Process pairs (length, width)
            # range(0, len-1, 2) → 0, 2, 4, ... (even indices)
            l = args[i]  # Length from current index
            b = args[i + 1]  # Width from next index
            total_area += l * b  # Add this rectangle's area to total
            # ANALOGY: Adding up areas of multiple rooms to get total house area
        print(f"Total Combined Area (from {len(args)} values): {total_area}")
        
A1 = Area(4, 5)  # 1 rectangle: 4*5 = 20
A2 = Area(2, 3, 4, 5)  # 2 rectangles: (2*3) + (4*5) = 6 + 20 = 26
A3 = Area(1, 2, 3, 4, 5, 6)  # 3 rectangles: (1*2)+(3*4)+(5*6) = 2+12+30 = 44
A4 = Area(10)  # Not enough values → error message
A5 = Area(*range(1, 21))  # 10 rectangles: 1*2 + 3*4 + ... + 19*20
# SAME constructor, accepts ANY even number of arguments - ultimate flexibility!


class Employee:  # Class with keyword arguments
    def __init__(self,**kwargs):  # **kwargs collects keyword args into dictionary
        self.name = kwargs.get('name','Karthik')  # Get 'name' or use default 'Karthik'
        # kwargs.get(key, default) safely retrieves value or returns default
        self.id = kwargs.get('id',0)  # Get 'id' or use default 0
        print(f"name : {self.name},Id : {self.id}")
        # ANALOGY: Form with optional fields that auto-fill defaults
        
e = Employee(name = "Ravi",id = 444)  # Provide both kwargs
# Output: name : Ravi,Id : 444
e2 = Employee(name = "Karim",id = 345)  # Provide both kwargs
# Output: name : Karim,Id : 345
# Could also do: Employee(name="John") → uses default id=0

#🔁 Method Overriding (child class replaces parent's method):
class Animal:  # Parent class with generic behavior
    def sound(self):  # Generic animal sound method
        print("Some generic Animal Sound")
        # ANALOGY: General "make noise" instruction
        
class Dog(Animal):  # Child class overriding parent's method
    def sound(self):  # OVERRIDE Animal's sound() method
        print("Dog Barks ")  # Dog-specific implementation
        # ANALOGY: Dog interprets "make noise" as "bark"
        
class Bird(Animal):  # Another child class overriding parent's method
    def sound(self):  # OVERRIDE Animal's sound() method
        print("Bird chirps")  # Bird-specific implementation
        # ANALOGY: Bird interprets "make noise" as "chirp"

A = [Dog(),Bird(),Animal()]  # List of different animal objects
for animal in A:  # Iterate through animals
    animal.sound()  # Call sound() on each - POLYMORPHIC CALL!
    # Dog.sound() prints "Dog Barks"
    # Bird.sound() prints "Bird chirps"  
    # Animal.sound() prints "Some generic Animal Sound"
    # SAME method name (sound), DIFFERENT behaviors - POLYMORPHISM in action!
    # ANALOGY: Pressing "play" on different instruments - each makes unique sound

'''
| Feature             | Method Overloading        | Method Overriding              |
|---------------------|---------------------------|--------------------------------|
| Where it occurs     | Same class                | Between parent and child class |
| Parameters          | Different                 | Same                           |
| Purpose             | Multiple versions of method | Change inherited behavior    |
| Python Support      | Not directly supported    | Fully supported                |
'''

#calling methods declared in parent class via sub class object.
class Animals:  # Parent class with method
    def speak(self):  # Parent's method
        print("SHouting louder")  # Parent's behavior
        
class Pig(Animals):  # Child class
    def speak(self):  # OVERRIDE parent's speak()
        super().speak()  # Call parent's version FIRST using super()
        # super() = reference to parent class (Animals)
        # ANALOGY: "Do what parent taught, THEN add my own style"
        print("shouting like a pig screaming")  # Add child's own behavior
        # Result: BOTH parent and child behaviors execute!

# Example usage:
# pig = Pig()
# pig.speak()
# Output:
# SHouting louder (from parent Animals)
# shouting like a pig screaming (from child Pig)
# This demonstrates EXTENDING parent behavior vs. REPLACING it entirely!







