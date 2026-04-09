'''
💼 CONCEPT: Employee Management System with Tkinter GUI - Full CRUD Application
================================================================================
ANALOGY: Think of this like a DIGITAL HR MANAGEMENT PORTAL with a graphical interface.
Instead of typing commands in console, the HR manager uses buttons and text boxes to manage employees.
It's like using a website form to fill out employee details - much more user-friendly!

REAL-WORLD COMPARISON:
- Tkinter window → HR software application window
- Input fields → Online form fields (ID, Name, Age, etc.)
- Buttons (Add, View, Update, Delete) → Action buttons in HR portal
- Text output box → Results display area
- messagebox popups → Confirmation/error alerts (like browser alerts)

KEY FEATURES:
✓ GUI-based interface (no console commands needed)
✓ Input validation with error popups
✓ Dynamic field updates using **kwargs
✓ Text widget for displaying results
✓ Professional layout with grid system
'''

# Creating a class Employee.

import tkinter as tk  # GUI module - creates windows, buttons, entry boxes
from tkinter import messagebox  # To show popup messages (alerts/confirmations)

# ---------------------- Employee Class ----------------------
class Employee:
    def __init__(self, Employee_id, Name, Age, Position, Department, Salary):
        # Initialize employee attributes (same as console version)
        self.Employee_id = Employee_id  # Unique ID
        self.Name = Name                # Full name
        self.Age = Age                  # Age (integer)
        self.Position = Position        # Job title
        self.Department = Department    # Department name
        self.Salary = Salary            # Salary amount

    def __str__(self):
        # Return a nicely formatted string of employee details
        # This method is called when displaying employee in text box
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
        self.Employees = {}  # Empty dictionary (like database table)

    def add_employees(self, emp):
        # Add employee if ID is unique - CREATE operation
        if emp.Employee_id in self.Employees:
            return False  # ID already exists - duplicate prevention
        self.Employees[emp.Employee_id] = emp  # Store employee object
        return True  # Success

    def get_employees(self, emp_id):
        # Get employee by ID, or None - READ operation
        return self.Employees.get(emp_id, None)  # Returns None if not found (safe lookup)

    def delete_employees(self, emp_id):
        # Remove employee by ID and return it - DELETE operation
        return self.Employees.pop(emp_id, None)  # Removes and returns employee, None if not found

    def update_employees(self, emp_id, **kwargs):
        # Update any given fields using dynamic input - UPDATE operation
        # **kwargs allows passing any number of field=value pairs
        # Example: update_employees(2, Name="John", Salary=50000)
        emp = self.Employees.get(emp_id)  # Get employee object
        if not emp:
            return False  # Employee not found
        for key, value in kwargs.items():
            # Loop through all provided key-value pairs
            setattr(emp, key, value)  # Set new value to attribute dynamically
            # setattr(obj, 'Name', 'John') is same as obj.Name = 'John'
        return True  # Success

    def list_all_employees(self):
        # Return list of all employee objects - LIST operation
        return list(self.Employees.values())  # Convert dict values to list

# ---------------------- GUI Class ----------------------
class EMS_GUI:
    def __init__(self, root):
        self.system = EmployeeManagementSystem()  # Create management system object (backend)
        self.root = root  # Main window object
        self.root.title("Employee Management System GUI")  # Window title (shown in title bar)

        # Input fields - Entry widgets for user input (like HTML input boxes)
        self.id_entry = tk.Entry(root)           # For Employee ID
        self.name_entry = tk.Entry(root)         # For Name
        self.age_entry = tk.Entry(root)          # For Age
        self.position_entry = tk.Entry(root)     # For Position
        self.department_entry = tk.Entry(root)   # For Department
        self.salary_entry = tk.Entry(root)       # For Salary
        self.update_field_entry = tk.Entry(root) # Which field to update (e.g., "Name")
        self.update_value_entry = tk.Entry(root) # New value for that field

        self.setup_layout()  # Set layout of GUI (arrange all widgets)

    def setup_layout(self):
        # --- Input Labels and Fields ---
        # Grid layout: .grid(row, column) positions widgets in table-like structure
        tk.Label(self.root, text="ID").grid(row=0, column=0)  # Label at row 0, column 0
        self.id_entry.grid(row=0, column=1)  # Entry box next to label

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
        self.update_field_entry.grid(row=6+6, column=1)  # row 12

        tk.Label(self.root, text="New Value").grid(row=14, column=0)
        self.update_value_entry.grid(row=7+7, column=1)  # row 14

        # --- Buttons ---
        # command= parameter links button click to method (event handling)
        tk.Button(self.root, text="Add", command=self.add).grid(row=2, column=3, padx = 50)
        tk.Button(self.root, text="View", command=self.view).grid(row=4, column=3, padx=50)
        tk.Button(self.root, text="Update", command=self.update_employee).grid(row=6, column=3, padx=50)
        tk.Button(self.root, text="Delete", command=self.delete).grid(row=8, column=3, padx=50)
        tk.Button(self.root, text="List All", command=self.list_all).grid(row=10, column=3, padx=50)

        # --- Output Text Box ---
        # Text widget - multiline text display area (like <textarea> in HTML)
        self.output = tk.Text(self.root, height=15, width=50)
        self.output.grid(row=16, columnspan=4, pady=10)  # Spans 4 columns

    # --- Add Employee ---
    def add(self):
        try:
            # Create Employee object from entry field values
            emp = Employee(
                int(self.id_entry.get()),        # Get ID and convert to integer
                self.name_entry.get(),           # Get name as string
                int(self.age_entry.get()),       # Get age and convert to integer
                self.position_entry.get(),       # Get position
                self.department_entry.get(),     # Get department
                int(self.salary_entry.get())     # Get salary and convert to integer
            )
            if self.system.add_employees(emp):   # Try to add employee
                messagebox.showinfo("Success", "Employee added!")  # Success popup
            else:
                messagebox.showwarning("Error", "Employee ID already exists!")  # Duplicate ID
        except:
            # If any conversion fails (non-integer ID, Age, Salary)
            messagebox.showerror("Error", "Invalid input. Please enter correct data.")

    # --- View Employee ---
    def view(self):
        try:
            emp = self.system.get_employees(int(self.id_entry.get()))  # Get employee by ID
            self.output.delete(1.0, tk.END)  # Clear text box (from line 1, char 0 to end)
            self.output.insert(tk.END, str(emp) if emp else "Employee not found!")  # Show employee info
        except:
            messagebox.showerror("Error", "Invalid ID")

    # --- Update Employee ---
    def update_employee(self):
        try:
            emp_id = int(self.id_entry.get())  # Get employee ID
            field = self.update_field_entry.get().strip()  # Get field name (remove whitespace)
            new_value = self.update_value_entry.get().strip()  # Get new value

            if not field:
                messagebox.showerror("Error", "Please enter the field to update.")
                return

            # Convert to integer for numeric fields
            if field in ["Age", "Salary"]:
                new_value = int(new_value)

            # Call update with dynamic field name: {field: new_value} creates dictionary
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
            removed = self.system.delete_employees(int(self.id_entry.get()))  # Delete by ID
            messagebox.showinfo("Deleted", f"Deleted: {removed.Name}" if removed else "Not Found.")
        except:
            messagebox.showerror("Error", "Invalid ID")

    # --- List All Employees ---
    def list_all(self):
        self.output.delete(1.0, tk.END)  # Clear output area
        for emp in self.system.list_all_employees():  # Loop through all employees
            self.output.insert(tk.END, str(emp) + "\n" + "-" * 40 + "\n")  # Show all employees

# ---------------------- Run Program ----------------------
if __name__ == "__main__":
    root = tk.Tk()  # Create main window object
    app = EMS_GUI(root)  # Initialize GUI app (sets up all widgets)
    root.mainloop()  # Run main event loop (keeps window open and responsive)

# EXAMPLE USAGE:
# 1. Fill in ID, Name, Age, Position, Department, Salary
# 2. Click "Add" button → Employee added to system
# 3. Enter ID and click "View" → Shows employee details in output box
# 4. Enter ID, Field (e.g., "Salary"), New Value (e.g., "60000"), click "Update"
# 5. Click "List All" → Shows all employees in output box
# 6. Enter ID and click "Delete" → Removes employee












