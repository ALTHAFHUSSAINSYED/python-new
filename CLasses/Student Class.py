'''
Create a class Student with private attributes rollNumber, name, and marks.
Provide setter methods for marks, and getter methods for rollNumber, name, and marks.
Ensure rollNumber and name cannot be modified after being set once.
'''

class Student:
    def __init__(self, rollNumber, name, marks=0):
        # Initialize private attributes
        self.__rollNumber = rollNumber
        self.__name = name
        self.__marks = marks

    # Setter for marks only
    def set_marks(self, marks):
        if marks < 0:
            raise ValueError("Marks cannot be negative.")
        self.__marks = marks

    # Getters for all three attributes
    def get_rollNumber(self):
        return self.__rollNumber

    def get_name(self):
        return self.__name

    def get_marks(self):
        return self.__marks

    def __str__(self):
        return (
            f"Student Roll Number: {self.__rollNumber}\n"
            f"Student Name       : {self.__name}\n"
            f"Student Marks      : {self.__marks}"
        )


# Demonstration
if __name__ == "__main__":
    s = Student(28, "Karthik")      # rollNumber & name set once here                      # shows rollNumber=28, name=Karthik, marks=0

    s.set_marks(400)               # only marks can be updated

    print(s)                        # updated marks reflected
