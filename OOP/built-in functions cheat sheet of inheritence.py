'''
CONCEPT: Built-in Functions for Inheritance in Python
======================================================
ANALOGY: Think of these functions as investigation tools for family trees:
- super() = Calling your parent to ask for help
- isinstance() = Checking if someone is part of a family
- issubclass() = Checking if one family descends from another
- hasattr() = Checking if someone has a specific skill
- getattr() = Asking someone to show their skill
- dir() = Listing all skills/traits someone has (including inherited)
- type() = Checking someone's exact identity
- __mro__ = Family tree showing inheritance order

These tools help you inspect and work with class hierarchies and inheritance.
'''

'''
🧾 Python Inheritance Cheat Sheet:
| Function/Tool      | Purpose                                                   | Example                                                                 |
|--------------------|-----------------------------------------------------------|-------------------------------------------------------------------------|
| `super()`          | Access parent class methods/attributes                    | `super().__init__()`                                                   |
| `isinstance(obj, Class)` | Check if an object is an instance of a class or subclass | `isinstance(dog, Animal)` → `True`                                     |
| `issubclass(ClassA, ClassB)` | Check if ClassA inherits from ClassB                    | `issubclass(Dog, Animal)` → `True`                                     |
| `getattr(obj, "attr")` | Get the value of an attribute                          | `getattr(car, "wheels")`                                               |
| `hasattr(obj, "attr")` | Check if object has an attribute                        | `hasattr(dog, "bark")`                                                 |
| `dir(obj)`         | List all attributes/methods of an object (incl. inherited)| `dir(my_object)`                                                       |
| `type(obj)`        | Get the type/class of an object                           | `type(dog)` → `<class '__main__.Dog'>`                                 |
| `__mro__`          | View Method Resolution Order for class hierarchy          | `Class.__mro__` or `Class.mro()`                                       |
'''
class Animal:  # Base class (parent)
    def speak(self):  # Method in parent class
        return "Some sound"  # Base behavior
        # ANALOGY: Basic communication skill all animals have

class Dog(Animal):  # Derived class (child) inheriting from Animal
    def speak(self):  # Override parent method
        return super().speak() + " + Bark"  # Call parent method + add Dog-specific behavior
        # super().speak() calls Animal's speak() method
        # ANALOGY: Dog uses basic animal communication + adds barking
        # super() = asking parent "What would you say?" then adding your own twist

dog = Dog()  # Create Dog instance
# ANALOGY: A specific dog (like a Golden Retriever)

print(isinstance(dog, Dog))          # True - dog is instance of Dog class
# isinstance checks if object belongs to a class (or its parent classes)
# ANALOGY: Checking if someone is a member of Dog family - Yes!

print(issubclass(Dog, Animal))       # True - Dog class inherits from Animal class
# issubclass checks if one class is derived from another
# ANALOGY: Checking if Dog family descends from Animal family - Yes!

print(getattr(dog, "speak")())       # Some sound + Bark - gets attribute and calls it
# getattr(obj, "attribute_name") retrieves attribute/method from object
# () at end calls the speak() method
# ANALOGY: Asking dog "Show me your speak skill" and dog demonstrates

print(type(dog))                     # <class '__main__.Dog'> - exact class of object
# type() returns the class that created the object
# ANALOGY: Checking exact identity card - says "Dog"

print(dog.__class__.__mro__)         # (<class '__main__.Dog'>, <class '__main__.Animal'>, <class 'object'>)
# __mro__ = Method Resolution Order - shows inheritance chain
# When you call dog.speak(), Python searches in order: Dog → Animal → object
# ANALOGY: Family tree showing: Dog descended from Animal descended from object (ultimate ancestor)
# This order determines which method gets called when there are multiple definitions

# Additional examples:
print(hasattr(dog, "speak"))        # True - dog has speak attribute
# hasattr checks if object has an attribute/method
# ANALOGY: Checking if dog knows how to speak - Yes!

print(dir(dog))                      # Lists ALL attributes/methods including inherited ones
# dir() returns list of all attributes/methods (from Dog, Animal, and object)
# ANALOGY: Complete resume showing all skills (own + inherited)

# Key Takeaways:
# 1. super() - Access parent class in child class
# 2. isinstance(obj, Class) - Check if obj is instance of Class (or its subclasses)
# 3. issubclass(A, B) - Check if class A inherits from class B
# 4. hasattr(obj, "attr") - Check if obj has attribute "attr"
# 5. getattr(obj, "attr") - Get value of attribute "attr" from obj
# 6. type(obj) - Get exact class of obj
# 7. __mro__ - See inheritance chain (method resolution order)
# 8. dir(obj) - List all attributes/methods (including inherited)
