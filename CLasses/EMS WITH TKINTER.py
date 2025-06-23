# Creating a class Employee.

import tkinter as tk  # GUI module
from tkinter import messagebox  # To show popup messages

# ---------------------- Employee Class ----------------------
class Employee:
    def __init__(self, Employee_id, Name, Age, Position, Department, Salary):
        # Initialize employee attributes
        self.Employee_id = Employee_id
        self.Name = Name
        self.Age = Age
        self.Position = Position
        self.Department = Department
        self.Salary = Salary

    def __str__(self):
        # Return a nicely formatted string of employee details
        return (f"Employee ID: {self.Employee_id}\n"
                f"Name: {self.Name}\n"
                f"Age: {self.Age}\n"
                f"Position: {self.Position}\n"
                f"Department: {self.Department}\n"
                f"Salary: ₹{self.Salary}")

# ------------------ Management System Class ------------------
class EmployeeManagementSystem:
    def __init__(self):
        # Dictionary to store employees using ID as key
        self.Employees = {}

    def add_employees(self, emp):
        # Add employee if ID is unique
        if emp.Employee_id in self.Employees:
            return False
        self.Employees[emp.Employee_id] = emp
        return True

    def get_employees(self, emp_id):
        # Get employee by ID, or None
        return self.Employees.get(emp_id, None)

    def delete_employees(self, emp_id):
        # Remove employee by ID and return it
        return self.Employees.pop(emp_id, None)

    def update_employees(self, emp_id, **kwargs):
        # Update any given fields using dynamic input
        emp = self.Employees.get(emp_id)
        if not emp:
            return False
        for key, value in kwargs.items():
            setattr(emp, key, value)  # Set new value to attribute
        return True

    def list_all_employees(self):
        # Return list of all employee objects
        return list(self.Employees.values())

# ---------------------- GUI Class ----------------------
class EMS_GUI:
    def __init__(self, root):
        self.system = EmployeeManagementSystem()  # Create management system object
        self.root = root
        self.root.title("Employee Management System GUI")  # Window title

        # Input fields
        self.id_entry = tk.Entry(root)
        self.name_entry = tk.Entry(root)
        self.age_entry = tk.Entry(root)
        self.position_entry = tk.Entry(root)
        self.department_entry = tk.Entry(root)
        self.salary_entry = tk.Entry(root)
        self.update_field_entry = tk.Entry(root)     # Which field to update
        self.update_value_entry = tk.Entry(root)     # New value

        self.setup_layout()  # Set layout of GUI

    def setup_layout(self):
        # --- Input Labels and Fields ---
        tk.Label(self.root, text="ID").grid(row=0, column=0)
        self.id_entry.grid(row=0, column=1)

        tk.Label(self.root, text="Name").grid(row=2, column=0)
        self.name_entry.grid(row=2, column=1)

        tk.Label(self.root, text="Age").grid(row=4, column=0)
        self.age_entry.grid(row=4, column=1)

        tk.Label(self.root, text="Position").grid(row=6, column=0)
        self.position_entry.grid(row=6, column=1)

        tk.Label(self.root, text="Department").grid(row=8, column=0)
        self.department_entry.grid(row=8, column=1)

        tk.Label(self.root, text="Salary").grid(row=10, column=0)
        self.salary_entry.grid(row=10, column=1)

        # --- Update Field and Value ---
        tk.Label(self.root, text="Field to Update (e.g. Name, Age)").grid(row=12, column=0)
        self.update_field_entry.grid(row=6+6, column=1)

        tk.Label(self.root, text="New Value").grid(row=14, column=0)
        self.update_value_entry.grid(row=7+7, column=1)

        # --- Buttons ---
        tk.Button(self.root, text="Add", command=self.add).grid(row=2, column=3, padx = 50)
        tk.Button(self.root, text="View", command=self.view).grid(row=4, column=3, padx=50)
        tk.Button(self.root, text="Update", command=self.update_employee).grid(row=6, column=3, padx=50)
        tk.Button(self.root, text="Delete", command=self.delete).grid(row=8, column=3, padx=50)
        tk.Button(self.root, text="List All", command=self.list_all).grid(row=10, column=3, padx=50)

        # --- Output Text Box ---
        self.output = tk.Text(self.root, height=15, width=50)
        self.output.grid(row=16, columnspan=4, pady=10)

    # --- Add Employee ---
    def add(self):
        try:
            emp = Employee(
                int(self.id_entry.get()),
                self.name_entry.get(),
                int(self.age_entry.get()),
                self.position_entry.get(),
                self.department_entry.get(),
                int(self.salary_entry.get())
            )
            if self.system.add_employees(emp):
                messagebox.showinfo("Success", "Employee added!")
            else:
                messagebox.showwarning("Error", "Employee ID already exists!")
        except:
            messagebox.showerror("Error", "Invalid input. Please enter correct data.")

    # --- View Employee ---
    def view(self):
        try:
            emp = self.system.get_employees(int(self.id_entry.get()))
            self.output.delete(1.0, tk.END)  # Clear text box
            self.output.insert(tk.END, str(emp) if emp else "Employee not found!")  # Show employee info
        except:
            messagebox.showerror("Error", "Invalid ID")

    # --- Update Employee ---
    def update_employee(self):
        try:
            emp_id = int(self.id_entry.get())
            field = self.update_field_entry.get().strip()
            new_value = self.update_value_entry.get().strip()

            if not field:
                messagebox.showerror("Error", "Please enter the field to update.")
                return

            if field in ["Age", "Salary"]:
                new_value = int(new_value)

            success = self.system.update_employees(emp_id, **{field: new_value})
            if success:
                messagebox.showinfo("Success", f"{field} updated.")
            else:
                messagebox.showerror("Error", "Update failed. Check ID or field name.")
        except ValueError:
            messagebox.showerror("Error", "Invalid ID or numeric value.")

    # --- Delete Employee ---
    def delete(self):
        try:
            removed = self.system.delete_employees(int(self.id_entry.get()))
            messagebox.showinfo("Deleted", f"Deleted: {removed.Name}" if removed else "Not Found.")
        except:
            messagebox.showerror("Error", "Invalid ID")

    # --- List All Employees ---
    def list_all(self):
        self.output.delete(1.0, tk.END)  # Clear output area
        for emp in self.system.list_all_employees():
            self.output.insert(tk.END, str(emp) + "\n" + "-" * 40 + "\n")  # Show all employees

# ---------------------- Run Program ----------------------
if __name__ == "__main__":
    root = tk.Tk()  # Create window
    app = EMS_GUI(root)  # Initialize GUI app
    root.mainloop()  # Run main event loop












