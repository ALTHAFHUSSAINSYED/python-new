'''
CONCEPT: Single Inheritance with Private Attributes
====================================================
ANALOGY: Think of this like a family lineage:
- Animal (parent) = General animal characteristics (has name, can speak)
- Dog (child) = Specific dog inheriting animal traits + adding dog-specific behavior (bark)
- Private __name = Like family secrets - accessed through proper channels (getters)

Key Concepts:
1. Single inheritance: Dog inherits from ONE parent (Animal)
2. Private attributes in parent: __name is private, accessed via get_name()
3. Method inheritance: Dog automatically gets speak() from Animal
4. Method extension: Dog adds its own bark() method
5. Child can call parent's getters: self.get_name() works in bark()

Create a base class Animal with a private attribute name and a method speak().
Create a derived class Dog that inherits from Animal and adds a method bark().
Demonstrate how the Dog class can access speak() from Animal.
'''

class Animal:  # Parent/Base class
    def __init__(self,name):  # Constructor with name parameter
        self.__name = name  # Private attribute (name mangling: _Animal__name)
        # Private means Dog can't directly access self.__name
        # ANALOGY: Family record kept in locked cabinet - need key (getter) to access
        
    def get_name(self):  # Public getter method to access private __name
        return self.__name  # Returns the private name
        # ANALOGY: Official way to ask "What's the animal's name?"
        
    def speak(self):  # Method that child classes will inherit
        return f"Animals will speak as barking"
        # General animal behavior - can be overridden by child classes

class Dog(Animal):  # Child class inherits from Animal (syntax: class Dog(Animal))
    # Dog automatically inherits: __init__, get_name(), speak()
    # Dog does NOT need to redefine these - CODE REUSE!
    
    def bark(self):  # Dog's own unique method (not in Animal)
        return f" {self.get_name()} is barking"  # Uses inherited get_name()
        # self.get_name() calls parent's public method to access private __name
        # ANALOGY: Child uses official channel to get family information
        # Dog-specific behavior added to inherited Animal behavior

dog = Dog("Snoopy")  # Create Dog instance - calls inherited Animal.__init__()
# When Dog("Snoopy") runs:
# 1. Python looks for __init__ in Dog - not found
# 2. Python looks in parent Animal - found! Uses Animal.__init__(self, "Snoopy")
# 3. Sets self.__name = "Snoopy" in Animal's namespace

print(dog.speak())  # Call inherited method from Animal
# Output: "Animals will speak as barking"
# Dog uses parent's speak() method without redefining it

print(dog.bark())  # Call Dog's own method
# Output: " Snoopy is barking"
# Dog's unique method that uses inherited get_name() to access private __name

# Benefits demonstrated:
# 1. Code reuse: Dog doesn't rewrite __init__, get_name(), speak()
# 2. Encapsulation maintained: __name stays private, accessed via getter
# 3. Extension: Dog adds bark() while keeping Animal's functionality
