'''
CONCEPT: Encapsulation with Setter and Getter Methods
======================================================
ANALOGY: Think of a person's information as confidential data in a locked safe:
- Private attributes (__name, __age) = locked inside safe
- Setter methods = controlled way to PUT data into safe (validation possible)
- Getter methods = controlled way to GET data from safe (can format output)

This pattern provides:
1. Data hiding - private attributes not directly accessible
2. Controlled access - only through setter/getter methods
3. Validation opportunity - setters can check data before storing
4. Flexibility - can change internal representation without affecting code using the class

1. Person Class:
Create a class Person with private attributes name and age.
Write setter methods set_name() and set_age() to set the values.
Write getter methods get_name() and get_age() to retrieve the values.
Demonstrate setting and getting values for the object.
'''

class Person:  # Person class demonstrating encapsulation pattern
    def __init__(self):  # Constructor initializes empty private attributes
        self.__name = None  # Private attribute - None means "not set yet"
        # __ prefix makes it private (name mangling: _Person__name)
        self.__age = None  # Private attribute - initialized to None
        # ANALOGY: Like empty form fields waiting to be filled
        
    def set_name(self,name):  # Setter method - provides controlled access to set __name
        self.__name = name  # Store name in private variable
        # Could add validation here: if not name.isalpha(): raise ValueError()
        
    def set_age(self,age):  # Setter method - provides controlled access to set __age
        self.__age = age  # Store age in private variable
        # Could add validation here: if age < 0: raise ValueError("Age must be positive")
        
    def get_name(self):  # Getter method - provides read access to __name
        return f"Name = {self.__name}"  # Returns formatted string
        # Getter can format output - internal representation can change without affecting callers
        
    def get_age(self):  # Getter method - provides read access to __age
        return f"Age = {self.__age}"  # Returns formatted string
        # Example of data abstraction - hiding internal format

P1 = Person()  # Create Person object - name and age are None initially
P1.set_name("Karthik")  # Set name using setter method
# Can't do P1.__name = "Karthik" - private attribute not accessible directly
P1.set_age(25)  # Set age using setter method
print(P1.get_name())  # Get and print name - Output: Name = Karthik
print(P1.get_age())  # Get and print age - Output: Age = 25

# Benefits of this pattern:
# 1. Can't accidentally set invalid data (if validation added to setters)
# 2. Internal representation can change without breaking code that uses Person
# 3. Can track/log when data is accessed or modified


