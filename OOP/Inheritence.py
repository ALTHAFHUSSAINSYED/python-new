'''
CONCEPT: Inheritance - Code Reuse Through Parent-Child Relationships
=====================================================================
ANALOGY: Think of inheritance like genetics:
- Parent class = Your parents who pass down traits (eye color, height)
- Child class = You, inheriting traits but also adding your own unique traits
- Methods/attributes = Inherited traits + your own new traits

Real-world example:
- Animal (parent) has speak() method
- Dog (child) inherits speak() AND adds bark() method
- Dog gets all Animal features FOR FREE + adds its own specialization

Inheritance is a core concept of object-oriented programming (OOP) that allows
one class (called a child class or derived class) to inherit the attributes and
methods of another class (called a parent class or base class).

This promotes code reuse, hierarchical classification, and makes your code more
modular and maintainable.

📚 Types of Inheritance in Python:

Type:
Single Inheritance :	A child class inherits from one parent class
                        ANALOGY: Child inherits from one set of parents
Multiple Inheritance :	A child class inherits from more than one parent class
                        ANALOGY: Adopting traits from multiple sources
Multilevel Inheritance : A class inherits from a child class which in turn inherits
                         from another class
                         ANALOGY: Grandparent → Parent → Child (family tree)
Hierarchical Inheritance : Multiple child classes inherit from a single parent class
                           ANALOGY: One parent, many children (siblings)
Hybrid Inheritance : Combination of two or more types above
                     ANALOGY: Complex family tree with multiple relationships

'''

class Parent:  # Parent/Base class - defines behavior that can be reused
    def habits(self):  # Method that child classes can inherit
        print("cooking")  # Parent's behavior
        # ANALOGY: Skill that parent teaches to child

class child(Parent):  # Child class inherits from Parent (syntax: class Child(Parent):)
    # child automatically gets habits() method from Parent - NO CODE DUPLICATION!
    def learning(self):  # Child adds its own unique method
        print("Learning from Parent")  # Child's own behavior
        # ANALOGY: Child learns parent's cooking + develops own skills

Child = child()  # Create instance of child class
Child.habits()  # Call inherited method from Parent class
# Output: "cooking" - child uses Parent's method without redefining it!
# ANALOGY: Child uses inherited skill
Child.learning()  # Call child's own method
# Output: "Learning from Parent" - child's unique method
# ANALOGY: Child's unique ability

# Key benefits of inheritance:
# 1. Code reuse - habits() doesn't need to be rewritten in child
# 2. Extensibility - child adds learning() while keeping habits()
# 3. Hierarchy - models real-world "is-a" relationships (dog IS-A animal)
