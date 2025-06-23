# Assignment 1: Student Information System

'''
Create a class Student
Instance variables: name, roll_no, grade
Class variable: school_name (same for all students)
Create 2 student objects and display their details using a method display_info()
'''

class Student:
    school_name = "Christ School"
    def __init__(self,name,roll_no,grade):
        self.name = name
        self.roll_no = roll_no
        self.grade = grade
    def display_info(self):
        print(f"School Name : {Student.school_name}\nName : {self.name}\nRoll No:{self.roll_no}\nGrade : {self.grade}")
S1 = Student("Rohit",21,"A+")
S2 = Student("Ravi",22,"A")
S1.display_info()
print()
S2.display_info()