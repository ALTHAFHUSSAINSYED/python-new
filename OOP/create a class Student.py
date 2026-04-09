'''
CONCEPT: Class Variables for Shared Data Across Objects
========================================================
ANALOGY: Think of students in a school:
- school_name (class variable) = The school building (same for ALL students)
- name, roll_no, grade (instance variables) = Personal details (unique to EACH student)

Real-world example:
- All students attend "Harvard University" (school_name = shared)
- Each student has unique name, student ID, and grade (instance variables)

# Assignment 1: Student Information System
'''

'''
Create a class Student
Instance variables: name, roll_no, grade
Class variable: school_name (same for all students)
Create 2 student objects and display their details using a method display_info()
'''

class Student:  # Student class with class and instance variables
    school_name = "Christ School"  # Class variable - shared by ALL Student objects
    # Defined at class level (outside __init__)
    # ANALOGY: School building name on sign - same for everyone who attends
    # All students belong to same school
    
    def __init__(self,name,roll_no,grade):  # Constructor for instance variables
        self.name = name  # Instance variable - unique student name
        self.roll_no = roll_no  # Instance variable - unique roll number (student ID)
        self.grade = grade  # Instance variable - unique grade/score
        # ANALOGY: Each student's personal ID card with unique details
        
    def display_info(self):  # Method to display student information
        print(f"School Name : {Student.school_name}\nName : {self.name}\nRoll No:{self.roll_no}\nGrade : {self.grade}")
        # Student.school_name - accessing class variable via class name
        # self.name, self.roll_no, self.grade - accessing instance variables
        # Shows both shared (school) and unique (student) information

S1 = Student("Rohit",21,"A+")  # Create first student object
# Instance variables: name="Rohit", roll_no=21, grade="A+"
# Class variable: school_name="Christ School" (shared, not passed as parameter)
S2 = Student("Ravi",22,"A")  # Create second student object
# Instance variables: name="Ravi", roll_no=22, grade="A"
# Both S1 and S2 share SAME school_name (class variable)

S1.display_info()  # Display first student's info
# Output: School Name: Christ School (class variable)
#         Name: Rohit, Roll No: 21, Grade: A+ (instance variables)
print()  # Blank line for readability
S2.display_info()  # Display second student's info
# Output: School Name: Christ School (class variable - SAME as S1)
#         Name: Ravi, Roll No: 22, Grade: A (instance variables - UNIQUE)

# Key demonstration:
# Student.school_name = "New School"  # Change class variable
# S1.display_info()  # Would show "New School"
# S2.display_info()  # Would also show "New School"
# ONE change to class variable affects ALL students!
# But: S1.name = "NewName" only affects S1, not S2