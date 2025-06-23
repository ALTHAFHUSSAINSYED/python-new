'''
💼 Employee Management System (EMS) – Theory
🔧 Purpose:
To manage employee data by performing CRUD (Create, Read, Update, Delete) operations
through a class-based system in Python.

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
________________________________________
Note : Add Graphical user interface tkinter

'''

import tkinter as tk
from tkinter import messagebox

# Employee class
class Employee:
    def __init__(self, Employee_ID, Name, Age, Position, Department, Salary):
        self.Employee_ID = Employee_ID
        self.Name = Name
        self.Age = Age
        self.Position = Position
        self.Department = Department
        self.Salary = Salary

    def get_details(self):
        return (
            f"EMP_ID    : {self.Employee_ID}\n"
            f"Name      : {self.Name}\n"
            f"Age       : {self.Age}\n"
            f"Position  : {self.Position}\n"
            f"Department: {self.Department}\n"
            f"Salary    : {self.Salary}"
        )

# Employee Management System class
class EmployeeManagementSystem:
    def __init__(self):
        self.employees = {}

    def add_employee(self, emp):
        if emp.Employee_ID in self.employees:
            return False
        self.employees[emp.Employee_ID] = emp
        return True

    def view_employee(self, emp_id):
        return self.employees.get(emp_id, None)

    def update_employee(self, emp_id, field, new_value):
        emp = self.employees.get(emp_id)
        if not emp:
            return False
        if hasattr(emp, field):
            setattr(emp, field, new_value)
            return True
        return False

    def delete_employee(self, emp_id):
        if emp_id in self.employees:
            del self.employees[emp_id]
            return True
        return False

    def list_all_employees(self):
        return [emp.get_details() for emp in self.employees.values()]

# GUI Class
class EMS_GUI:
    def __init__(self, root):
        self.system = EmployeeManagementSystem()
        self.root = root
        self.root.title( "Employee Management System")

        # Labels and entries
        labels = ["Employee ID", "Name", "Age", "Position", "Department", "Salary"]
        self.entries = {}
        for idx, label in enumerate(labels):
            tk.Label(root, text=label).grid(row=idx, column=0, sticky="w", padx=10, pady=5)
            entry = tk.Entry(root)
            entry.grid(row=idx, column=1, pady=5)
            self.entries[label] = entry

        # Buttons
        tk.Button(root, text="Add", command=self.add_employee).grid(row=0, column=2, padx=20)
        tk.Button(root, text="View", command=self.view_employee).grid(row=1, column=2, padx=20)
        tk.Button(root, text="Update", command=self.update_employee).grid(row=2, column=2, padx=20)
        tk.Button(root, text="Delete", command=self.delete_employee).grid(row=3, column=2, padx=20)
        tk.Button(root, text="List All", command=self.list_all).grid(row=4, column=2, padx=20)

        # Output Text Box
        self.output = tk.Text(root, height=15, width=70)
        self.output.grid(row=7, column=0, columnspan=3, pady=10)

    def add_employee(self):
        try:
            emp = Employee(
                self.entries["Employee ID"].get(),
                self.entries["Name"].get(),
                int(self.entries["Age"].get()),
                self.entries["Position"].get(),
                self.entries["Department"].get(),
                float(self.entries["Salary"].get())
            )
            if self.system.add_employee(emp):
                messagebox.showinfo("Success", "Employee added successfully.")
            else:
                messagebox.showerror("Error", "Employee ID already exists.")
        except ValueError:
            messagebox.showerror("Error", "Invalid input. Check age and salary fields.")

    def view_employee(self):
        emp_id = self.entries["Employee ID"].get()
        emp = self.system.view_employee(emp_id)
        self.output.delete("1.0", tk.END)
        if emp:
            self.output.insert(tk.END, emp.get_details())
        else:
            self.output.insert(tk.END, "Employee not found.")

    def update_employee(self):
        emp_id = self.entries["Employee ID"].get()
        field = self.entries["Position"].get()  # Reuse this for demo — could be dropdown
        new_value = self.entries["Department"].get()  # Same here for simplicity
        if self.system.update_employee(emp_id, field, new_value):
            messagebox.showinfo("Success", f"{field} updated.")
        else:
            messagebox.showerror("Error", "Update failed. Check Employee ID or field.")

    def delete_employee(self):
        emp_id = self.entries["Employee ID"].get()
        if self.system.delete_employee(emp_id):
            messagebox.showinfo("Success", "Employee deleted.")
        else:
            messagebox.showerror("Error", "Employee ID not found.")

    def list_all(self):
        employees = self.system.list_all_employees()
        self.output.delete("1.0", tk.END)
        if employees:
            for detail in employees:
                self.output.insert(tk.END, detail + "\n" + "-"*40 + "\n")
        else:
            self.output.insert(tk.END, "No employees found.")

# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = EMS_GUI(root)
    root.mainloop()





























