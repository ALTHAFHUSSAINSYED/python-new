'''
CONCEPT: Multiple Inheritance - Inheriting from Multiple Parent Classes
========================================================================
ANALOGY: Think of a Manager like a person who has TWO sets of skills:
- Person skills (name, age, introduce) - inherited from Person class
- Employee skills (salary, work) - inherited from Employee class
- Manager combines BOTH + adds management skill

This is like someone who:
- Inherits family traits from parents (Person)
- Learns professional skills from job training (Employee)
- Develops unique management abilities (Manager)

Python allows a class to inherit from MULTIPLE parents simultaneously!

Multiple Inheritance:
Create a class Person with private attributes name and age, and a method introduce().
Create a class Employee with private attribute salary and a method work().
Create a derived class Manager that inherits from both Person and Employee. Add a method manage().
Demonstrate how the Manager class can access methods from both Person and Employee.
'''

class Person:  # First parent class - handles personal information
    def __init__(self,name,age):  # Constructor for personal data
        self.__name = name  # Private attribute - person's name
        self.__age = age  # Private attribute - person's age
        # ANALOGY: Birth certificate data (personal information)
        
    def introduce(self):  # Method for self-introduction
        return f"Hi My name is : {self.__name} and am {self.__age} years old."
        # General introduction using private attributes
        
    def get_name(self):  # Getter for private __name
        return self.__name  # Provides controlled access
        
    def get_age(self):  # Getter for private __age
        return self.__age  # Provides controlled access

class Employee:  # Second parent class - handles employment information
    def __init__(self,salary):  # Constructor for employment data
        self.__salary = salary  # Private attribute - employee's salary
        # ANALOGY: Payroll data (professional information)
        
    def work(self):  # Method describing work
        return f"I am working as techie and my salary is {self.__salary}"
        # Job-related behavior
        
    def get_salary(self):  # Getter for private __salary
        return self.__salary  # Provides controlled access

class Manager(Person,Employee):  # Multiple inheritance - inherits from BOTH Person AND Employee
    # Syntax: class Manager(Person, Employee) - order matters for MRO (Method Resolution Order)
    # Manager gets ALL methods from both Person and Employee!
    # ANALOGY: Manager has personal identity + professional identity
    
    def __init__(self,name,age,salary):  # Manager's constructor takes ALL parameters
        Person.__init__(self,name,age)  # Explicitly call Person's __init__ to set name, age
        # Must explicitly initialize BOTH parents since Python can't guess which to call first
        Employee.__init__(self,salary)  # Explicitly call Employee's __init__ to set salary
        # ANALOGY: Filling out personal form + employment form
        
    def manage(self):  # Manager's unique method - uses data from BOTH parents
        return f"I am manager I will manage\nemployee Name :{self.get_name()}\nAnd his Age : {self.get_age()}\nAnd his salary is : {self.get_salary()} "
        # self.get_name() - inherited from Person
        # self.get_age() - inherited from Person
        # self.get_salary() - inherited from Employee
        # Manager accesses methods from BOTH parent classes!

m = Manager("John",28,40000)  # Create Manager with personal + employment data
# Manager object has:
# - Person attributes (__name, __age)
# - Employee attributes (__salary)
# - All methods from Person, Employee, AND Manager

print(m.introduce())  # Call method inherited from Person
# Output: "Hi My name is : John and am 28 years old."
# Manager uses Person's introduce() method

print(m.work())  # Call method inherited from Employee
# Output: "I am working as techie and my salary is 40000"
# Manager uses Employee's work() method

print(m.manage())  # Call Manager's own method
# Output shows name (Person), age (Person), salary (Employee)
# Manager's method accesses data from BOTH parent classes!

# Benefits of Multiple Inheritance:
# 1. Combines functionality from multiple sources
# 2. Models complex real-world relationships
# 3. Avoids code duplication across unrelated hierarchies
# Note: Can be complex - use carefully to avoid "diamond problem"!