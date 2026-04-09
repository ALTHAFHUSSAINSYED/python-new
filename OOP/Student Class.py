'''
CONCEPT: Encapsulation with Private Attributes and Immutable Fields
====================================================================
ANALOGY: Think of a student ID card:
- Roll number and name are PRINTED (can't be changed after creation)
- Marks are written in PENCIL (can be updated with setters)
- Private attributes (__variable) are like locked drawers - only class methods have the key

KEY CONCEPTS:
1. Private attributes (__ prefix) - hidden from direct external access
2. Getter methods - read-only access to private data
3. Setter methods - controlled way to modify private data
4. Immutability pattern - rollNumber and name can't be changed after __init__()

Create a class Student with private attributes rollNumber, name, and marks.
Provide setter methods for marks, and getter methods for rollNumber, name, and marks.
Ensure rollNumber and name cannot be modified after being set once.
'''

class Student:  # Student class demonstrating encapsulation
    def __init__(self, rollNumber, name, marks=0):  # Constructor with required and optional params
        # Initialize private attributes (__ prefix makes them private)
        self.__rollNumber = rollNumber  # Private - set once, can't be changed (immutable)
        # ANALOGY: Like a permanent student ID number printed on card
        self.__name = name  # Private - set once, can't be changed (immutable)
        self.__marks = marks  # Private but mutable (can be changed via set_marks())
        # ANALOGY: Like a grade that can be updated

    # Setter for marks only
    def set_marks(self, marks):  # Public method to safely modify private __marks
        if marks < 0:  # Validation - prevent invalid data
            raise ValueError("Marks cannot be negative.")  # Error if marks < 0
        self.__marks = marks  # Update private variable if valid
        # Only marks has setter - rollNumber and name DON'T (immutable pattern)

    # Getters for all three attributes
    def get_rollNumber(self):  # Public method to READ private __rollNumber
        return self.__rollNumber  # Return value but can't modify from outside
        # Read-only access pattern

    def get_name(self):  # Public method to READ private __name
        return self.__name  # Return value but can't modify from outside

    def get_marks(self):  # Public method to READ private __marks
        return self.__marks  # Return current marks value

    def __str__(self):  # Magic method - defines string representation of object
        # Called automatically by print() and str()
        return (
            f"Student Roll Number: {self.__rollNumber}\n"
            f"Student Name       : {self.__name}\n"
            f"Student Marks      : {self.__marks}"
        )  # Formatted multi-line string showing all student info


# Demonstration
if __name__ == "__main__":  # Only runs if file is executed directly (not imported)
    s = Student(28, "Karthik")  # rollNumber & name set once here
    # Creates student with rollNumber=28, name="Karthik", marks=0 (default)                      # shows rollNumber=28, name=Karthik, marks=0

    s.set_marks(400)               # only marks can be updated

    print(s)                        # updated marks reflected
