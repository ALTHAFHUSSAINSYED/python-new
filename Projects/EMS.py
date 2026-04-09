'''
💼 CONCEPT: Employee Management System (EMS) - Console Version with CRUD Operations
====================================================================================
ANALOGY: Think of this like a DIGITAL FILING CABINET for employee records.
Instead of physical folders in a filing cabinet, we store employee objects in a dictionary.
The manager can add new folders (employees), view their contents, update information, or remove old files.

REAL-WORLD COMPARISON:
- Physical filing cabinet → Dictionary (employees_table)
- Employee folder → Employee object (with ID, name, age, position, dept, salary)
- Filing system rules → EmployeeManagementSystem class
- Manager's actions → CRUD operations (Create, Read, Update, Delete)

CRUD OPERATIONS:
1️⃣ CREATE (Add) → Add new employee to filing cabinet
2️⃣ READ (View/List) → View one employee or list all employees
3️⃣ UPDATE → Modify employee's details (age, salary, position, etc.)
4️⃣ DELETE → Remove employee from system

KEY FEATURES:
- Employee class with __str__ method for formatted display
- Dictionary storage with employee_id as key
- Optional parameters in Update() method (only update provided fields)
- Error handling for missing employees
- Demonstration of all CRUD operations in main()

write a simple program based on this.                                                                                                                      💼 Employee Management System (EMS) – Theory
🔧 Purpose:
To manage employee data by performing CRUD (Create, Read, Update, Delete) operations through a class-based system in Python.
________________________________________
📦 Functionalities Explained
1.	Create (Add New Employee):
o	The manager can add a new employee by entering their details.
o	Each employee has unique attributes like:
	Employee ID
	Name
	Age
	Position
	Department
	Salary
o	The system stores these employee objects in a collection (typically a dictionary with ID as key).
2.	Read (View Employee Details):
o	The manager can view details of a specific employee using their ID.
o	The manager can also request a list of all employees with full details in a readable format.
3.	Update (Modify Employee Info):
o	The system allows updates to any field of an employee record (e.g., age, salary, position).
o	The employee is identified using their ID, and only the specified fields are changed.
4.	Delete (Remove Employee):
o	The manager can remove an employee's record from the system using their ID.
o	This ensures the system stays current and clean.
________________________________________
🧱 Structure:
•	Employee Class:
o	Represents a single employee.
o	Contains attributes and a method to return formatted details.
•	EmployeeManagementSystem Class:
o	Manages all employee objects.
o	Implements CRUD functionalities:
	add_employee()
	view_employee()
	update_employee()
	delete_employee()
	list_all_employees()
Tkinter is the standard Python library used for building Graphical User Interfaces
(GUIs) — like windows, buttons, text fields, forms, etc.
It comes pre-installed with Python, so you don’t need to install anything extra.
'''

import tkinter as tk

class Employee :
    def __init__(self,Employee_ID,Name,Age,Position,Department,Salary):
        self.Employee_ID = Employee_ID
        self.Name = Name
        self.Age = Age
        self.Position = Position
        self.Department = Department
        self.Salary = Salary

    def __str__(self):
        return f"Employee ID : {self.Employee_ID}\nName : {self.Name}\nAge : {self.Age}\nPosition : {self.Position}\nDepartment : {self.Department}\nSalary : ${self.Salary}\n"

class EmployeeManagementSystem :
    def __init__(self) :
        self.employees_table = {}

    def Add(self,employee_id,name,age,position,department,salary):
        # Add new employee - CREATE operation
        if employee_id in self.employees_table :
            # Check if employee ID already exists (duplicate prevention)
            print(f"Employee {name} already exists !")
        else:
            # Create new Employee object and store in dictionary
            new_employee = Employee(employee_id,name,age,position,department,salary)
            self.employees_table[employee_id] = new_employee  # Add to filing cabinet
            print(f"Employee {name} added successfully!")  # Success message

    def View(self,employee_id):
        # View employee details - READ operation
        if employee_id in self.employees_table :
            # Employee found - print their details using __str__ method
            print(f"Employee Details :\n{self.employees_table[employee_id]}")
        else :
            # Employee not found (this line has a bug - will crash if ID doesn't exist)
            print(f"Employee with ID {employee_id} not found!")

    def Update(self,employee_id,name = None,age = None,position = None,department = None,salary = None):
        # Update employee details - UPDATE operation
        # Uses optional parameters (None = don't change that field)
        if employee_id in self.employees_table :
            employee = self.employees_table[employee_id]  # Get employee object
            # Update only fields that are provided (not None)
            if name : employee.Name = name
            if age : employee.Age = age
            if position : employee.Position = position
            if department : employee.Department = department
            if salary : employee.Salary = salary
            print(f"Employee ID : {employee_id} updated successfully!")
        else :
            # Employee not found
            print(f"Employee ID : {employee_id} not found!")

    def Delete(self,employee_id):
        # Delete employee - DELETE operation
        if employee_id in self.employees_table :
            employee = self.employees_table[employee_id]  # Get employee before deleting
            del self.employees_table[employee_id]  # Remove from dictionary
            print( f"Employee ID Associated with {employee.Name} was deleted successfully!")
        else :
            # Employee not found
            print(f"Employee ID {employee_id} was not found!")

    def List_all(self):
        # List all employees - shows entire filing cabinet contents
        if not self.employees_table:
            # Dictionary is empty
            print(f"Employee Table is empty!")
        else:
            # Loop through all employees and print each one
            for employee in self.employees_table.values():
                print(employee)  # Calls __str__ method
                print("-" * 30,"\n")  # Separator line



def main() :
    # Main function - demonstrates all CRUD operations
    EMS = EmployeeManagementSystem()  # Create empty EMS system
    
    # CREATE operations - add 5 employees
    EMS.Add(1,"Althaf",24,"Analyst","IT",40000)
    EMS.Add(2,"Karthik",25,"Developer",department= "MECHANIC",salary = 80000)
    EMS.Add(3,"Ravi",28,"DevOps","CSE",70000)
    EMS.Add(4,"Rajesh",30,"SENIOR ANALYST","IT",120000)
    EMS.Add(5,"JACK",21,"TRAINEE","CSE",30000)
    
    # UPDATE operation - change Karthik's details
    EMS.Update(2,"Karthik",age = 24,position = "Developer",department ="CSE",salary = 90000)
    print()
    
    # READ operation - view Karthik's updated details
    EMS.View(2)
    
    # DELETE operation - remove JACK from system
    print(f"Deleting the Employee associated with : {EMS.employees_table[5]}")
    EMS.Delete(5)
    print()
    
    # READ ALL operation - display all remaining employees
    print(f"List All the Employee Records : \n")
    EMS.List_all()
    
if __name__ == "__main__" :
    # Entry point - runs main() when script is executed directly
    main()

# EXAMPLE OUTPUT:
# Employee Althaf added successfully!
# Employee Karthik added successfully!
# Employee Ravi added successfully!
# Employee Rajesh added successfully!
# Employee JACK added successfully!
# Employee ID : 2 updated successfully!
# 
# Employee Details :
# Employee ID : 2
# Name : Karthik
# Age : 24
# Position : Developer
# Department : CSE
# Salary : $90000
# 
# (Shows all 4 remaining employees after deletion)






