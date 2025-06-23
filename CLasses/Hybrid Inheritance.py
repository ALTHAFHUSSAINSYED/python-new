'''
Create a base class Animal with a private attribute name and method eat().
Create a derived class Bird with a private attribute wing_span and method fly().
Create another base class Mammal with a private attribute fur_color and method walk().
Create a class Bat that inherits from both Bird and Mammal. Add a method screech().
Demonstrate how the Bat class can access methods from both Bird and Mammal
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

class Animal:
    def __init__(self, name):
        self.__name = name

    def eat(self):
        return f"{self.__name} is eating."

    def get_name(self):
        return self.__name


class Bird(Animal):
    def __init__(self, name, wing_span):
        Animal.__init__(self,name)
        self.__wing_span = wing_span

    def fly(self):
        return f"{self.get_name()} is flying with a wingspan of {self.__wing_span} meters."

    def get_wing_span(self):
        return self.__wing_span


class Mammal(Animal):
    def __init__(self, name, fur_color):
        Animal.__init__(self,name)
        self.__fur_color = fur_color

    def walk(self):
        return f"{self.get_name()} is walking with {self.__fur_color} fur."

    def get_fur_color(self):
        return self.__fur_color


class Bat(Bird, Mammal):
    def __init__(self, name, wing_span, fur_color):
        Bird.__init__(self, name, wing_span)
        Mammal.__init__(self, name, fur_color)

    def screech(self):
        return (f"Bat named {self.get_name()} is screeching.\n"
                f"Wingspan: {self.get_wing_span()} meters\n"
                f"Fur color: {self.get_fur_color()}")


# Demonstration
bat = Bat("Bruce", 1.5, "Black")
print(bat.eat())        # From Animal
print(bat.fly())        # From Bird
print(bat.walk())       # From Mammal
print(bat.screech())    # From Bat


'''
🔍 How to Know When to Use super() vs. Direct Parent Init?

Situation	Use super()	Use ParentClass.__init__()
Single inheritance	✅ Yes — clean and future-proof	✅ Optional, but not preferred
Multiple inheritance (simple)	✅ If all classes use super()	❌ Avoid — can break MRO chain
Hybrid or complex inheritance	⚠️ Only if ALL base classes use super() and accept **kwargs	✅ Safer — call each base class directly
You want predictable constructor calls	❌ Can be confusing in complex trees	✅ Direct calls give control

✅ Rule of Thumb
Use super() only when:
All parent classes are cooperative (i.e., they also use super()),
Constructors are designed to accept *args or **kwargs to allow chaining.
Use ParentClass.__init__() when:
You have complex inheritance (like hybrid),
You want full control and clarity over which __init__() gets called,
Some parent classes do not use super().
'''
class Animal:
    def __init__(self, name, **kwargs):
        super().__init__(**kwargs)
        self.__name = name

    def eat(self):
        return f"{self.__name} is eating."

    def get_name(self):
        return self.__name


class Bird(Animal):
    def __init__(self, wing_span, **kwargs):
        super().__init__(**kwargs)
        self.__wing_span = wing_span

    def fly(self):
        return f"{self.get_name()} is flying with a wingspan of {self.__wing_span} meters."

    def get_wing_span(self):
        return self.__wing_span


class Mammal(Animal):
    def __init__(self, fur_color, **kwargs):
        super().__init__(**kwargs)
        self.__fur_color = fur_color

    def walk(self):
        return f"{self.get_name()} is walking with {self.__fur_color} fur."

    def get_fur_color(self):
        return self.__fur_color


class Bat(Bird, Mammal):
    def __init__(self, name, wing_span, fur_color):
        super().__init__(name=name, wing_span=wing_span, fur_color=fur_color)

    def screech(self):
        return (f"{self.get_name()} screeches loudly! It has a wingspan of {self.get_wing_span()} meters "
                f"and {self.get_fur_color()} fur.")


# Demonstration
bat = Bat("Bruce", 1.5, "black")
print(bat.eat())         # from Animal
print(bat.fly())         # from Bird
print(bat.walk())        # from Mammal
print(bat.screech())     # from Bat
