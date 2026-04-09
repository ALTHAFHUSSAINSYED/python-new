'''
CONCEPT: Object-Oriented Programming (OOP) in Python - Complete Guide
======================================================================
ANALOGY: Think of OOP like building with LEGO blocks:
- CLASS = The instruction manual (blueprint) showing how to build something
- OBJECT = The actual LEGO creation you build following the manual
- ATTRIBUTES = The properties (color, size, shape) of your LEGO creation
- METHODS = The actions your LEGO creation can do (move, make sound, light up)

Real-world example: Dog
- Class Dog = Blueprint defining what ALL dogs have
- object1 = Dog() = One specific dog (like your neighbor's golden retriever)
- Attributes = name, color, breed (data about THIS dog)
- Methods = bark(), run(), play() (what THIS dog can do)
'''

# Oops Concept
'''

#OOP (Object-Oriented Programming) is not a language at all, but a programming paradigm
(a way of organizing code around “objects”).
#Definiion of Oops:
#A programming paradigm based on the concept of “objects”,
which bundle data (attributes) and behavior (methods) together.
Key idea: Model software as a collection of interacting objects,
mirroring real-world entities.
#Oops is a way of approach,developing,designing the software,in real-time.
#Oops is a way of writing programs using objects of classes.
OOP Paradigm: Python is a multiparadigm language—it supports procedural, functional,
and object-oriented styles equally well.
#Oops concepts contains of topics such as :

# Class : - Class is simply a blue print of an object.
A template or blueprint that defines a new type: it specifies a set of attributes
(data) and methods (behavior) that its instances (objects) will have.
# Class :-  Class consists of properties of an object
Definition: A concrete instance of a class, created at runtime.
It has its own state (attribute values) and can invoke the class’s methods.

#Object :- Object is an instance of class.
#Object :- Object consists of data and methods.
ex : - Dog is a class
       properties of a Dog :
       data : name,color,gender
       methods or functions : barking,running,playing.
       combination of data and methods of dog is object.
Classes & Objects:
Python uses (keyword)class MyClass(variable or name of a class): to define a class and
instance(object variable) = MyClass() to create an object.Everything in Python is an object
(even functions and modules).

#abstraction : hiding the unnecessary or confidential data.
The technique of hiding internal details and showing only the necessary
features of an object.
Python doesn’t enforce access levels, but you can use the abc module to define abstract
base classes and @abstractmethod to require subclasses to implement methods.

#encapsulation : wrapping up of data  and functions into a single unit.
The practice of bundling data (attributes) and methods that operate on that data into a
single unit (the class), and controlling access (e.g. via public, protected, private).
Python’s attributes are public by default.
A single leading underscore (e.g. _value) is a convention for “protected,” and a double
leading underscore (e.g. __value) invokes name-mangling to make “private” attributes
harder (but not impossible) to access outside the class.

#inheretence :- creating a sub-class from main-class and using its properties.
A mechanism by which a new class (the subclass or derived class) reuses, extends, or
modifies behavior of an existing class (the base class or superclass).
Python supports single and multiple inheritance:
class Base: ...
class Sub(Base): ...
class Multi(Sub, AnotherBase): ...

#polymerphism :- same function or method can  act as different methods or functions.
The ability for different classes to be treated through the same interface,
with each class providing its own implementation.
*Forms:
Method overriding: Subclasses provide their own version of a base-class method.
Duck typing: “If it quacks like a duck…”—objects of different types can be used
interchangeably if they implement the required methods.
Method overriding works exactly as described.
Duck typing (“if it quacks like a duck…”) is the dominant form of polymorphism.

'''

# creation of class & object:
class Dog: # main class - defines Dog blueprint
 species = "Canis familiaris" # class variable - shared by ALL Dog objects
 # Class variable = like "all humans have 2 eyes" - same for everyone
 
 def dog_data(self,name,color,gender): # instance method to set dog's personal data
  # self = reference to THIS specific dog object
  # ANALOGY: self is like "me" - points to the current dog we're working with
  self.name = name  # instance variable - THIS dog's name
  self.color = color # instance variable - THIS dog's color
  self.gender = gender # instance variable - THIS dog's gender
  # Instance variables = unique to each dog (like your fingerprint - unique to you)
  
 def dog_functions(self,action1,action2): # instance method to set dog's actions
  self.action1 = action1 # instance variable - first action THIS dog can do
  self.action2 = action2 # instance variable - second action THIS dog can do
  
 def dog_data_and_functions_display(self): # instance method to display all info
  print(f"Dog Details :\nSpecies : {self.species}\nName : {self.name}\ncolor : {self.color}\ngender : {self.gender}")
  # {self.species} accesses class variable
  # {self.name}, {self.color}, {self.gender} access instance variables
  print(f"Dog actions : {self.action1}\nDog actions : {self.action2}")

object1 = Dog() # object creation - creates one specific dog from Dog blueprint
# ANALOGY: Like building a LEGO car from instructions - object1 is the car you built
type(object1).species = "Indian species" # changing class variable value
# type(object1) gets the Dog class, modifies species for ALL future Dog objects
object1.dog_data("Puppy","Brown","Male") #instance variable arguments passing
# Sets THIS dog's name="Puppy", color="Brown", gender="Male"
object1.dog_functions("Barking","Running") #instance variable arguments passing
# Sets THIS dog's actions: action1="Barking", action2="Running"
object1.dog_data_and_functions_display() # calling instance method on the class instance i.e; object1.
# Displays all information about object1 (THIS specific dog)
print(type(object1)) # prints the class of object1 (Dog)
# Output: <class '__main__.Dog'> - shows object1 is an instance of Dog class

'''
Here’s how each OOP term maps to your Dog class, plus a one-line definition for each:


Term             In Your Code	                  Definition
Class variable : species = "Canis familiaris"  :  A value defined on the class itself, 
                                                  shared by every instance.
                                                  
Instance variables : self.name, self.color,    :  Attributes created on each object via 
                     self.gender, self.action1,   self.xxx = …; each instance has its own copy.
                     self.action2
                      	
Object variable	: object1 = Dog()	           :  The name/reference in your scope that 
                                                  points to a Dog instance.

Instance methods :dog_data(...),dog_functions(),: Functions defined in a class that take 
(aka object methods):dog_data_and_functions_display(...):self and operate on that instance’s data.	

Class methods  : none (you’d need @classmethod :  Methods that take cls instead of self 
                 def …(cls): … to have one)       and can modify class-level state.
                 
Static methods : none (you’d need @staticmethod : Namespace-contained functions that take 
                 def …(): … to have one)          neither self nor cls, behaving like 
                                                  plain functions in the class.
                                                  

Inside any method, self is a reference to the specific object you’re working on.
self.name = "Puppy"
you are telling Python:
On this particular object (the one called self right now), create an attribute called 
name and set its value to "Puppy".”
here 'self' (a particular object)refer to object1.
✅ self is not a keyword in Python.
✅ You can use any other valid variable name instead of self. (Like this, obj, 
instance, etc.)
✅ self is just a convention — it refers to the instance of the class (the object) 
and is used to access methods attributes(i.e; values passed after creating an object 
ex:- name value, color value) and methods.

'''
# creating a class and object program without using display() method and print the attributes.

class Cat: # main class - defines Cat blueprint
 species = "Red cat species" # class variable - shared by all Cat objects
 
 def cat_data(refer,name,color,gender): # instance method (using 'refer' instead of 'self')
  # 'refer' is just like 'self' - you can use ANY name (not a keyword)
  # ANALOGY: self/refer/obj all mean "THIS specific object I'm working with"
  refer.name = name # instance variable - THIS cat's name
  refer.color = color # instance variable - THIS cat's color
  refer.gender = gender # instance variable - THIS cat's gender
  
 def cat_actions(self,action1,action2): # instance method (back to using 'self')
  self.action1 = action1 # instance variable - first action
  self.action2 = action2 # instance variable - second action
  
obj1 = Cat() # object creation - creates one specific cat
print("cat details :")
print(obj1.species) # printing class variable value (shared by all cats)
obj1.cat_data("sisly","white","male") # giving attribute values to THIS cat
# name="sisly", color="white", gender="male"
obj1.cat_actions("eat","play") # giving action values
print(f"Name : {obj1.name}\nColor : {obj1.color}\nGender : {obj1.gender}\nMan actions : {obj1.action1},{obj1.action2}") 
# Manually printing each attribute (no display method used)
# Note: Says "Man actions" but should be "Cat actions" - typo in original

# 2nd method - # creating a class and object program without using display() method
# and print the attributes.

class Man: # main class - demonstrates __init__() constructor
 species = "Homo sapiens" # class variable - shared by all Man objects
 
 def __init__(self, name, color, gender, action1, action2): # __init__ = CONSTRUCTOR method
  # __init__() automatically runs when object is created
  # ANALOGY: Like an assembly line - parts (parameters) go in, finished product (object) comes out
  self.name = name # instance variable - automatically set during creation
  self.color = color # instance variable
  self.gender = gender # instance variable
  self.action1 = action1 # instance variable
  self.action2 = action2 # instance variable
  
obj2 = Man("RAMU", "Black", "Male", "Work", "Sleep") # object creation WITH __init__()
# When this line runs, __init__() AUTOMATICALLY gets called with these values
# No need for separate obj2.man_data() call - __init__ does it all at once!
print("Man details:")
print(f"Species: {obj2.species}\nName: {obj2.name}\nColor: {obj2.color}\nGender: {obj2.gender}\nMan actions: {obj2.action1},{obj2.action2}") 
# Printing all attributes - notice obj2 is ready to use immediately after creation

'''
when obj2 = Man("RAMU", "Black", "Male", "Work", "Sleep")  is executed, Python 
automatically calls __init__(), and sets the name and color.

__init__() automatically sets up the object with initial values when the object is created.

* __init__() is a special method (also called a constructor) in Python classes.
It automatically runs when you create an object from a class.
It is used to initialize (set up) the object's attributes with values.

Why we use __init__():
To immediately assign values to object attributes when the object is created.
To avoid calling extra methods manually after object creation (makes code shorter 
and cleaner).
To ensure every object starts with proper values.

When to use __init__():
When you want every object to be ready-to-use immediately after being created.
When your class needs specific data (like name, age, color, etc.) for each object.
When you want to force users to pass important information while creating an object.



'''
