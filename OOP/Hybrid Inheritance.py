'''
CONCEPT: Hybrid Inheritance - Combining Multiple Inheritance Patterns
======================================================================
ANALOGY: Think of a bat as a hybrid creature:
- Animal base class = Common ancestor (all animals eat)
- Bird intermediate class = Flying ability (has wings)
- Mammal intermediate class = Fur and walking ability
- Bat final class = Combines BOTH Bird and Mammal traits (flies AND has fur)

Hybrid inheritance = Multiple inheritance + Multilevel inheritance
This is like a family tree where a child inherits from parents who themselves inherit from grandparents.

# Assignment: Create a base class Animal with a private attribute name and method eat().
# Create a derived class Bird with a private attribute wing_span and method fly().
# Create another base class Mammal with a private attribute fur_color and method walk().
# Create a class Bat that inherits from both Bird and Mammal. Add a method screech().
# Demonstrate how the Bat class can access methods from both Bird and Mammal
'''
'''
class Animal:
    def __init__(self,name):
        self.__name = name
    def eat(self):
        return "Eating the Food"
    def get_name(self):
        return self.__name
class Bird(Animal):
    def __init__(self,name,wing_span):
        super().__init__(name)
        self.__wing_span = wing_span
    def fly(self):
        return f"{self.get_name()} is Flying and his wing_span is {self.__wing_span}"
    def get_wing_span(self):
        return self.__wing_span
class Mammal(Animal):
    def __init__(self,fur_color,name):
        super().__init__(name)
        self.__fur_color = fur_color
    def walk(self):
        return f"Mammal nammed {self.get_name()} of {self.__fur_color}is walking"
    def get_fur_color(self):
        return self.__fur_color
class Bat(Bird,Mammal):
    def __init__(self,name,wing_span,fur_color):
        Bird.__init__(self,name,wing_span)
        Mammal.__init__(self,name,fur_color)
    def sreech(self):
        return f"Bat nammed {self.get_name()} with wing_span of {self.get_wing_span()} of coloured {self.get_fur_color()} is screeching."

b = Bat("Alex",20,"Black")
print(b.sreech())
'''

'''
# APPROACH 1: Direct Parent Initialization (Safer for Hybrid Inheritance)
# This approach gives explicit control over which parent's __init__() is called
'''
class Animal:  # Base class - common ancestor for all animals
    def __init__(self, name):  # Constructor with animal name
        self.__name = name  # Private attribute - name mangling makes it _Animal__name
        # ANALOGY: Birth certificate with name (protected from direct access)

    def eat(self):  # Method available to all animals
        return f"{self.__name} is eating."  # Returns eating message with name
        # ANALOGY: Universal behavior - all animals eat

    def get_name(self):  # Getter method to access private name
        return self.__name  # Returns the private name
        # ANALOGY: Showing ID when requested


class Bird(Animal):  # Bird inherits from Animal (multilevel inheritance starts)
    def __init__(self, name, wing_span):  # Constructor needs both name and wingspan
        Animal.__init__(self,name)  # Direct call to Animal's __init__ (not super())
        # ANALOGY: Register as Animal first, then add Bird-specific traits
        self.__wing_span = wing_span  # Private attribute for wingspan
        # ANALOGY: Measuring wings after birth

    def fly(self):  # Bird-specific method
        return f"{self.get_name()} is flying with a wingspan of {self.__wing_span} meters."
        # Uses inherited get_name() method + own wing_span
        # ANALOGY: Using family name (inherited) while showing wings (own trait)

    def get_wing_span(self):  # Getter for wingspan
        return self.__wing_span


class Mammal(Animal):  # Mammal also inherits from Animal (parallel inheritance)
    def __init__(self, name, fur_color):  # Constructor needs name and fur color
        Animal.__init__(self,name)  # Direct call to Animal's __init__
        # ANALOGY: Register as Animal first, then add Mammal-specific traits
        self.__fur_color = fur_color  # Private attribute for fur color
        # ANALOGY: Recording fur color after birth

    def walk(self):  # Mammal-specific method
        return f"{self.get_name()} is walking with {self.__fur_color} fur."
        # Uses inherited get_name() + own fur_color
        # ANALOGY: Walking with family name tag and unique fur coat

    def get_fur_color(self):  # Getter for fur color
        return self.__fur_color


class Bat(Bird, Mammal):  # HYBRID INHERITANCE: Bat inherits from BOTH Bird and Mammal
    # Inheritance order matters: Bird first, then Mammal (Method Resolution Order - MRO)
    # ANALOGY: Child inherits from both parents simultaneously
    
    def __init__(self, name, wing_span, fur_color):  # Constructor needs ALL attributes
        Bird.__init__(self, name, wing_span)  # Initialize Bird part first
        Mammal.__init__(self, name, fur_color)  # Initialize Mammal part second
        # Direct initialization ensures BOTH parents are properly initialized
        # ANALOGY: Getting traits from both parents explicitly

    def screech(self):  # Bat-specific method
        return (f"Bat named {self.get_name()} is screeching.\n"  # Uses Animal's method
                f"Wingspan: {self.get_wing_span()} meters\n"      # Uses Bird's method
                f"Fur color: {self.get_fur_color()}")             # Uses Mammal's method
        # ANALOGY: Combining traits from entire family tree


# Demonstration - Bat can access methods from ALL classes in hierarchy
bat = Bat("Bruce", 1.5, "Black")  # Create bat with name, wingspan, fur color
# Bat has: name (from Animal), wing_span (from Bird), fur_color (from Mammal)
print(bat.eat())        # From Animal - inherited through Bird and Mammal
print(bat.fly())        # From Bird - flying ability
print(bat.walk())       # From Mammal - walking ability
print(bat.screech())    # From Bat - unique screeching behavior
# Bat demonstrates HYBRID: has methods from Animal (base), Bird (flying), Mammal (walking), and Bat (screeching)


'''
🔍 THEORY: super() vs. Direct Parent Initialization
====================================================
ANALOGY: Think of initialization like assembling a toy that has parts from multiple manufacturers:
- super() = Following assembly instructions that pass control automatically (cooperative)
- ParentClass.__init__() = Manually assembling each part yourself (explicit control)

When to Use super():
✅ Single inheritance - clean and future-proof
✅ Multiple inheritance where ALL classes use super() cooperatively
✅ When classes accept **kwargs to allow chaining

When to Use ParentClass.__init__():
✅ Hybrid or complex inheritance (like our Bat example)
✅ You want predictable, explicit constructor calls
✅ Some parent classes don't use super()
✅ You need full control over initialization order

Rule of Thumb:
- Use super() when all parent classes are "cooperative" (designed to work together)
- Use ParentClass.__init__() when you want clarity and explicit control

How to Know When to Use super() vs. Direct Parent Init?

Situation	                              | Use super()	            | Use ParentClass.__init__()
------------------------------------------|---------------------------|---------------------------
Single inheritance	                      | ✅ Yes — clean            | ✅ Optional, not preferred
Multiple inheritance (simple)	          | ✅ If all use super()     | ❌ Avoid — breaks MRO
Hybrid or complex inheritance	          | ⚠️ Only if ALL use super()| ✅ Safer — direct control
You want predictable constructor calls	  | ❌ Can be confusing       | ✅ Direct calls give control
'''

'''
# APPROACH 2: Using super() with **kwargs (Cooperative Inheritance)
# This approach requires ALL parent classes to use super() and accept **kwargs
# ANALOGY: Assembly line where each station passes work to next automatically
'''
class Animal:  # Base class using cooperative inheritance pattern
    def __init__(self, name, **kwargs):  # Accepts name + any extra keyword args
        super().__init__(**kwargs)  # Pass remaining kwargs up the chain (to object)
        # ANALOGY: Processing your part then passing remaining work forward
        self.__name = name  # Store name after super() call
        # super() in base class is like end of assembly line - passes to object class

    def eat(self):  # Eating behavior
        return f"{self.__name} is eating."

    def get_name(self):  # Getter for name
        return self.__name


class Bird(Animal):  # Bird uses cooperative super() pattern
    def __init__(self, wing_span, **kwargs):  # Takes wing_span + extra kwargs
        super().__init__(**kwargs)  # Pass remaining kwargs to Animal
        # ANALOGY: Process Bird-specific traits, pass rest to Animal
        self.__wing_span = wing_span  # Store wingspan after super() call
        # super() ensures Animal gets remaining kwargs (like name)

    def fly(self):  # Flying behavior
        return f"{self.get_name()} is flying with a wingspan of {self.__wing_span} meters."

    def get_wing_span(self):  # Getter for wingspan
        return self.__wing_span


class Mammal(Animal):  # Mammal uses cooperative super() pattern
    def __init__(self, fur_color, **kwargs):  # Takes fur_color + extra kwargs
        super().__init__(**kwargs)  # Pass remaining kwargs to Animal
        # ANALOGY: Process Mammal-specific traits, pass rest to Animal
        self.__fur_color = fur_color  # Store fur color after super() call
        # super() follows MRO (Method Resolution Order) to call next class

    def walk(self):  # Walking behavior
        return f"{self.get_name()} is walking with {self.__fur_color} fur."

    def get_fur_color(self):  # Getter for fur color
        return self.__fur_color


class Bat(Bird, Mammal):  # Hybrid inheritance with cooperative super()
    # MRO (Method Resolution Order): Bat → Bird → Mammal → Animal → object
    # ANALOGY: Chain of command - each level processes then delegates
    
    def __init__(self, name, wing_span, fur_color):  # Takes all required attributes
        super().__init__(name=name, wing_span=wing_span, fur_color=fur_color)
        # super() with kwargs allows ALL parent classes to extract their parameters
        # MRO ensures: Bird gets wing_span, Mammal gets fur_color, Animal gets name
        # ANALOGY: Distributing package contents to correct departments automatically

    def screech(self):  # Bat-specific behavior
        return (f"{self.get_name()} screeches loudly! It has a wingspan of {self.get_wing_span()} meters "
                f"and {self.get_fur_color()} fur.")
        # Accesses: get_name() from Animal, get_wing_span() from Bird, get_fur_color() from Mammal


# Demonstration - cooperative inheritance with super()
bat = Bat("Bruce", 1.5, "black")  # Create bat - super() distributes params via MRO
# super() follows MRO to ensure each parent gets its required parameters
print(bat.eat())         # from Animal - base class method
print(bat.fly())         # from Bird - flying behavior
print(bat.walk())        # from Mammal - walking behavior
print(bat.screech())     # from Bat - screeching behavior

# Key Differences:
# Approach 1 (Direct): Explicit control, easier to understand, safer for complex inheritance
# Approach 2 (super()): Follows MRO automatically, requires **kwargs, all classes must cooperate
# 
# Best Practice: For hybrid inheritance like Bat, Approach 1 (direct) is clearer and more reliable

