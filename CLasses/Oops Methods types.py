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
class Student:
    def show(self): #self or any string variable
        print("This is an instance method.")
ob =Student() # object creation
ob.show() #calling statement which presents in the instance method

#✅ 1. Instance Methods  daily life example:
'''
Works with object's attributes.
Needs to create an object first.
You (an object) have your own name, age, hobbies.
You can write your diary because it is specific to you.
(Different objects = different diaries)
'''
class Dairy:
    dairy = "My Dairy"
    def dairy_data(self,name,age,hobbies):
        self.name = name
        self.age = age
        self.hobbies = hobbies
dir = Dairy()
dir2 = Dairy()
dir.dairy_data("Rohit",24,"Playing")
type(dir2).dairy = "MY FAV DAIRY"
dir2.dairy_data("Jack",24,"Watching Movies")
print(f"{dir.dairy} :\nName : {dir.name}\nAge : {dir.age}\nHobbies : {dir.hobbies}\n")
print(f"{dir2.dairy} :\nName : {dir2.name}\nAge : {dir2.age}\nHobbies : {dir2.hobbies}")




#✅ 2. Class Methods :
class Student: # main class
    school = "ABC School" # class variable
    @classmethod #is a built-in Python decorator # needs to be inside the class.
    def get_school(cls): # class method, we can use cls or any string variable as parameter
                         # Methods must be inside the class body (proper indentation)
        print(cls.school)
# No object created
#When you call:
Student.get_school()   # class name. class method
#Python automatically sends the class Student into cls.
#So inside get_school(), cls.school means Student.school.
#cls is just like self, but for the class, not the object.

#✅ 2. Class Methods with daily life ex :
'''
Works with class attributes (common to all objects).
Can be called on class itself.
In a school, rules are same for every student.
"All students must wear uniform" — a common rule for all.
'''
class School:
    @classmethod
    def uniform(cls,dress):
        cls.dress = dress
    @classmethod
    def person(cls,name):
        cls.name = name
        print(f"{cls.name} is {cls.dress}")
School.uniform("Weared uniform")
School.person("jack")

#✅ 3. Static Methods daily life eg:
'''
Independent utility — doesn't need object or class data.
Used for general helper functions.
A calculator in your bag —
Anyone can use it to add two numbers,
It doesn't care who you are (object) or which school (class) you are from!
'''
class Student:
    @staticmethod #is a built-in Python decorator
    def add(x, y):
        return x + y
print(Student.add(2,4))

#✅ 4. Magic Methods:
class Student:
    def __init__(self, name): #__init__ is a constructor used to initialize attribute values
                              # immediately after object creation
        self.name = name
S = Student("Rohit")
print(S.name)

#✅ 4. Magic Methods daily life examples :
'''
Magic Method  Purpose                   Example Usage
__init__()    Object constructor        Setting attributes when object is created
__str__()     String representation     Customizing object print output(adding description)
__add__()     Addition of objects (+)   Adding two objects
__eq__()      Equality check (==)       Comparing objects
__del__()     Destructor (cleanup)      Cleaning up resources before object destruction

'''

'''
Decorator                                 Used for
@classmethod                         :    Decorating a method inside a class
@dataclass, @staticmethod, @property :    Also for methods (special behavior)
@some_custom_class_decorator         :    Would be for the whole class

'''