'''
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
        if employee_id in self.employees_table :
            print(f"Employee {name} already exists !")
        else:
            new_employee = Employee(employee_id,name,age,position,department,salary)
            self.employees_table[employee_id] = new_employee

    def View(self,employee_id):
        if employee_id in self.employees_table :
            print(f"Employee Details :\n{self.employees_table[employee_id]}")
        else :
            print(f"Employee Details : {self.employees_table[employee_id]} not exists!")

    def Update(self,employee_id,name = None,age = None,position = None,department = None,salary = None):
        if employee_id in self.employees_table :
            employee = self.employees_table[employee_id]
            if name : employee.Name = name
            if age : employee.Age = age
            if position : employee.Position = position
            if department : employee.Department = department
            if salary : employee.Salary = salary
            print(f"Employee ID : {employee_id} updated successfully!")
        else :
            print(f"Employee ID : {self.employees_table[employee_id]} not exists!")

    def Delete(self,employee_id):
        if employee_id in self.employees_table :
            employee = self.employees_table[employee_id]
            del self.employees_table[employee_id]
            print( f"Employee ID Associated with {employee.Name} was deleted successfully!")
        else :
            print(f"Employee ID Associated with {self.employees_table[employee_id]} was not found!")

    def List_all(self):
        if not self.employees_table:
            print(f"Employee Table is empty!")
        else:
            for employee in self.employees_table.values():
                print(employee)
                print("-" * 30,"\n")



def main() :
    EMS = EmployeeManagementSystem()
    EMS.Add(1,"Althaf",24,"Analyst","IT",40000)
    EMS.Add(2,"Karthik",25,"Developer",department= "MECHANIC",salary = 80000)
    EMS.Add(3,"Ravi",28,"DevOps","CSE",70000)
    EMS.Add(4,"Rajesh",30,"SENIOR ANALYST","IT",120000)
    EMS.Add(5,"JACK",21,"TRAINEE","CSE",30000)
    EMS.Update(2,"Karthik",age = 24,position = "Developer",department ="CSE",salary = 90000)
    print()
    EMS.View(2)
    print(f"Deleting the Employee associated with : {EMS.employees_table[5]}")
    EMS.Delete(5)
    print()
    print(f"List All the Employee Records : \n")
    EMS.List_all()
if __name__ == "__main__" :
    main()






