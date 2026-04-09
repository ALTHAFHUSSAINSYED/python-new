'''
CONCEPT: Four Types of Methods in Python OOP
============================================
ANALOGY: Think of a school system to understand different method types:

1. INSTANCE METHODS (self) = Student's personal diary
   - Each student has their own diary with unique entries
   - Operates on individual objects (self parameter)
   - Example: diary_data() - each student's personal data
   
2. CLASS METHODS (@classmethod, cls) = School-wide rules
   - Rules apply to ALL students (like uniform policy)
   - Operates on the class itself (cls parameter)
   - Example: get_school() - same school name for everyone
   
3. STATIC METHODS (@staticmethod) = Calculator in your bag
   - Utility function anyone can use
   - Doesn't need object or class data (no self/cls)
   - Example: add(x, y) - general math function
   
4. MAGIC METHODS (__init__, __str__) = Special powers
   - Built-in Python behaviors with double underscores
   - Automatically called in special situations
   - Example: __init__() runs when object is created
'''

# Types of Methods in Oops Python :

'''

Type of Method    Works With            Decorator       First Parameter
Instance Method   Object (Instance)     No decorator    self or any string variable
Class Method      Class                 @classmethod    cls or any string variable
Static Method     Independent           @staticmethod   None

Four types of methods are there in Python Oops :

* Instance Methods
* Class Methods
* Static Methods
* Magic Methods (special methods like __init__(), __str__())

✅ 1. Instance Methods :

Definition: Methods that operate on an instance (object) of the class.
First parameter: self
Purpose: Access or modify instance variables.

✅ 2. Class Methods :

Definition: Methods that operate on the class itself.
First parameter: cls
python Decorator: @classmethod
Purpose: Access or modify class variables.
Important points:
Methods must be inside the class body (proper indentation).
@classmethod needs to be inside the class.
@classmethod is a built-in Python decorator not a class decorator
It is used to mark a method inside a class as a class method.
cls parameter refers to the class itself (not an object).
It lets you access class variables and class methods inside a class method.

✅ 3. Static Methods:

Definition: Methods that don't operate on instance or class directly.
First parameter: None (no self, no cls)
Decorator: @staticmethod
Purpose: Perform independent tasks; utility functions.

✅ 4. Magic Methods:

Special built-in methods that start and end with double underscores.
Examples: __init__(), __str__(), __len__()
Purpose: Add special behavior to your classes (like object creation, printing, comparison, etc.).


'''

#✅ 1. Instance Methods :
class Student:  # Simple class to demonstrate instance method
    def show(self):  # Instance method - first parameter is self
        # self refers to the object that calls this method
        print("This is an instance method.")  # Method behavior
        # ANALOGY: Each student can introduce themselves (instance action)
        
ob = Student()  # Create object/instance of Student class
# ANALOGY: Enrolling a new student
ob.show()  # Call instance method on object
# Python automatically passes 'ob' as self: Student.show(ob)
# ANALOGY: Student introducing themselves

#✅ 1. Instance Methods  daily life example:
'''
Works with object's attributes.
Needs to create an object first.
You (an object) have your own name, age, hobbies.
You can write your diary because it is specific to you.
(Different objects = different diaries)
'''
class Dairy:  # Class to store personal diary data
    dairy = "My Dairy"  # Class variable - same for all instances initially
    # ANALOGY: Default diary cover name
    
    def dairy_data(self, name, age, hobbies):  # Instance method to set personal data
        self.name = name  # Create instance variable name for this object
        self.age = age  # Create instance variable age for this object
        self.hobbies = hobbies  # Create instance variable hobbies for this object
        # ANALOGY: Writing personal entries in YOUR diary (each person different)
        
dir = Dairy()  # Create first diary object
dir2 = Dairy()  # Create second diary object (separate from dir)
# ANALOGY: Two different people buying diaries

dir.dairy_data("Rohit", 24, "Playing")  # Set Rohit's personal data
# Creates: dir.name="Rohit", dir.age=24, dir.hobbies="Playing"

type(dir2).dairy = "MY FAV DAIRY"  # Modify class variable for dir2's class
# Changes the class variable to new value (affects class, not instance initially)
# ANALOGY: Customizing diary cover name

dir2.dairy_data("Jack", 24, "Watching Movies")  # Set Jack's personal data
# Creates: dir2.name="Jack", dir2.age=24, dir2.hobbies="Watching Movies"
# Jack's data completely independent from Rohit's data

print(f"{dir.dairy} :\nName : {dir.name}\nAge : {dir.age}\nHobbies : {dir.hobbies}\n")
# Prints Rohit's diary: "My Dairy" (class var) with Rohit's personal data (instance vars)

print(f"{dir2.dairy} :\nName : {dir2.name}\nAge : {dir2.age}\nHobbies : {dir2.hobbies}")
# Prints Jack's diary: "MY FAV DAIRY" (modified class var) with Jack's personal data
# Demonstrates: Class variable vs instance variables, separate objects have separate data




#✅ 2. Class Methods :
class Student:  # Class to demonstrate class methods
    school = "ABC School"  # Class variable - shared by ALL Student objects
    # ANALOGY: School name is same for every student
    
    @classmethod  # Decorator marking this as a class method (must be inside class)
    # @classmethod is a built-in Python decorator (NOT a class decorator)
    # It marks a method inside a class as a class method
    def get_school(cls):  # Class method - first parameter is cls (refers to class itself)
        # cls = Student class (automatically passed by Python)
        # Methods must be inside the class body (proper indentation)
        print(cls.school)  # Access class variable using cls
        # cls.school = Student.school = "ABC School"
        # ANALOGY: Announcing school name (same for all students)
        
# No object created - class methods can be called on class directly
# When you call:
Student.get_school()  # Calling class method using class name
# Python automatically sends the class Student into cls parameter
# So inside get_school(), cls.school means Student.school
# cls is just like self, but for the class, not the object
# ANALOGY: School announcing its name without needing a specific student

#✅ 2. Class Methods with daily life ex :
'''
Works with class attributes (common to all objects).
Can be called on class itself.
In a school, rules are same for every student.
"All students must wear uniform" — a common rule for all.
'''
class School:  # Class to demonstrate class-level rules
    @classmethod  # Decorator for class method
    def uniform(cls, dress):  # Class method to set uniform rule
        cls.dress = dress  # Create class variable 'dress' (shared by all)
        # ANALOGY: Setting school uniform policy (applies to everyone)
        
    @classmethod  # Decorator for class method
    def person(cls, name):  # Class method to display person with uniform status
        cls.name = name  # Create class variable 'name'
        print(f"{cls.name} is {cls.dress}")  # Access both class variables
        # ANALOGY: Checking if person follows school's uniform rule
        
School.uniform("Weared uniform")  # Set uniform rule at class level
# Creates: School.dress = "Weared uniform" (class variable)

School.person("jack")  # Check person's uniform status
# Creates: School.name = "jack", then prints: "jack is Weared uniform"
# Demonstrates: Class methods work with class-level data (shared by all)

#✅ 3. Static Methods daily life eg:
'''
Independent utility — doesn't need object or class data.
Used for general helper functions.
A calculator in your bag —
Anyone can use it to add two numbers,
It doesn't care who you are (object) or which school (class) you are from!
'''
class Student:  # Class containing utility method
    @staticmethod  # Decorator marking this as static method (must be inside class)
    # @staticmethod is a built-in Python decorator
    def add(x, y):  # Static method - NO self, NO cls parameters
        return x + y  # Independent calculation (doesn't use class/instance data)
        # ANALOGY: Calculator function - works for anyone, doesn't need personal/school info
        
print(Student.add(2, 4))  # Call static method using class name: returns 6
# No object needed, no class data accessed
# Static methods are just utility functions grouped inside a class for organization
# ANALOGY: Using calculator - doesn't matter who you are, 2+4 always equals 6

#✅ 4. Magic Methods:
class Student:  # Class demonstrating magic method
    def __init__(self, name):  # __init__ is a magic method (constructor)
        # __init__ is called automatically when object is created
        # Used to initialize attribute values immediately after object creation
        self.name = name  # Set instance variable during object creation
        # ANALOGY: Birth certificate - name assigned when baby is born
        
S = Student("Rohit")  # Create Student object - __init__ automatically called
# Python internally does: S.__init__("Rohit")
# Creates: S.name = "Rohit"
print(S.name)  # Access the name set by __init__: prints "Rohit"
# ANALOGY: Creating student record - name automatically recorded at enrollment

#✅ 4. Magic Methods daily life examples :
'''
Magic Method  Purpose                   Example Usage
__init__()    Object constructor        Setting attributes when object is created
__str__()     String representation     Customizing object print output(adding description)
__add__()     Addition of objects (+)   Adding two objects
__eq__()      Equality check (==)       Comparing objects
__del__()     Destructor (cleanup)      Cleaning up resources before object destruction

ANALOGY for Magic Methods:
__init__() = Birth certificate (initialize person's data when born)
__str__()  = Business card (how you introduce yourself when printed)
__add__()  = Combining things (like adding money from two wallets)
__eq__()   = Identity check (comparing if two people are same)
__del__()  = Funeral (cleanup when person/object is destroyed)
'''

'''
Decorator                                 Used for
@classmethod                         :    Decorating a method inside a class
@dataclass, @staticmethod, @property :    Also for methods (special behavior)
@some_custom_class_decorator         :    Would be for the whole class

Note: @classmethod and @staticmethod are METHOD decorators (inside class)
They modify how individual methods behave, not the entire class
'''