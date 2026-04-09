'''
💼 CONCEPT: Advanced Employee Management System - Multi-Field Update Version
==============================================================================
ANALOGY: Think of this like an ENHANCED HR PORTAL with bulk editing capabilities.
Instead of updating one field at a time, the HR manager can update multiple fields simultaneously.
It's like editing a spreadsheet where you can change Name, Age, AND Salary all at once!

REAL-WORLD COMPARISON:
- Single field update (previous version) → Editing one column at a time in Excel
- Multi-field update (this version) → Selecting multiple cells and editing them together
- Clear entries button → Reset form button on websites
- Comma-separated input → CSV-like data entry

IMPROVEMENTS OVER PREVIOUS VERSION:
✓ Bulk field updates (e.g., "Name,Age" with "John,30")
✓ Auto-clear entries after successful add
✓ Enhanced error handling with exception messages
✓ More professional layout and spacing
'''

import tkinter as tk  # GUI framework
from tkinter import messagebox  # Popup dialogs

# Employee class - represents single employee record
class Employee:
    def __init__(self,Emp_id,Name,Age,Position,Department,Salary):
        # Constructor - initializes all employee attributes
        self.Emp_id = Emp_id            # Unique employee ID
        self.Name = Name                # Full name
        self.Age = Age                  # Age (integer)
        self.Position = Position        # Job title
        self.Department = Department    # Department name
        self.Salary = Salary            # Salary amount

    def __str__(self):
        # String representation for display
        return (f"Employee_id : {self.Emp_id}\n"
                f"Name : {self.Name}\n"
                f"Age : {self.Age}\n"
                f"Position : {self.Position}\n"
                f"Department : {self.Department}\n"
                f"Salary : ${self.Salary}")

# Backend management system class
class EmployeeManagementSystem:
    def __init__(self):
        # Initialize empty employee dictionary
        self.employees = {}  # key = ID, value = Employee object

    def add_employees(self,emp):
        # Add new employee - returns False if duplicate ID
        if emp.Emp_id in self.employees :
            return False  # ID already exists
        self.employees[emp.Emp_id] = emp  # Store employee
        return True  # Success

    def get_employees(self,Emp_id):
        # Retrieve employee by ID - returns None if not found
        return self.employees.get(Emp_id,None)  # Safe lookup

    def delete_employees(self,Emp_id):
        # Remove employee by ID - returns removed employee or None
        return self.employees.pop(Emp_id,None)  # pop removes and returns

    def update_employees(self,Emp_id, **kwargs):
        # Update multiple employee fields dynamically
        # **kwargs = dictionary of field names and new values
        emp = self.employees.get(Emp_id)  # Get employee object
        if not emp:
            return False  # Employee not found
        for key,value in kwargs.items():
            # Loop through all provided updates
            setattr(emp,key,value)  # Set attribute dynamically
            # setattr(emp, 'Name', 'John') is same as emp.Name = 'John'
        return True  # Success

    def list_all_employees(self):
        # Return list of all employee objects
        return list(self.employees.values())  # Convert dict values to list

# GUI Application class
class EMS_GUI :
    def __init__(self,root):
        self.root = root  # Main window
        self.system = EmployeeManagementSystem()  # Backend system
        self.root.title("EMPLOYEE MANAGEMENT SYSTEM APPLICATION")  # Window title

        #entries
        # Create Entry widgets for all input fields
        self.id = tk.Entry(root)                    # Employee ID input
        self.name = tk.Entry(root)                  # Name input
        self.age = tk.Entry(root)                   # Age input
        self.position =tk.Entry(root)               # Position input
        self.department = tk.Entry(root)            # Department input
        self.salary = tk.Entry(root)                # Salary input
        self.update_fields = tk.Entry(root)         # Fields to update (comma-separated)
        self.update_field_values = tk.Entry(root)   # New values (comma-separated)

        #setup_layout
        self.setup_layout()  # Arrange all widgets in window

    def setup_layout(self):
        # Layout all Labels and Entry widgets using grid system
        # grid(row, column) positions widgets in table-like layout
        
        tk.Label(self.root, text = "Employee_id").grid(row = 2, column = 0)
        self.id.grid(row =2 , column = 1)

        tk.Label(self.root, text = "Name").grid(row = 4, column = 0)
        self.name.grid(row = 4, column =1)

        tk.Label(self.root, text = "Age").grid(row = 6, column = 0)
        self.age.grid(row = 6, column = 1)

        tk.Label(self.root, text = "Position").grid(row = 8, column = 0)
        self.position.grid(row = 8, column =1)

        tk.Label(self.root, text = "Department").grid(row = 10, column =0)
        self.department.grid(row = 10, column =1)

        tk.Label(self.root, text = "Salary").grid(row = 12, column =0)
        self.salary.grid(row = 12, column = 1)

        # Multi-field update inputs (KEY FEATURE of this version)
        tk.Label(self.root, text = "Fields eg : Name,Age").grid(row = 14, column =0)
        self.update_fields.grid(row = 14, column =1)

        tk.Label(self.root, text = "Values eg : Ramu,26").grid(row = 16, column =0)
        self.update_field_values.grid(row = 16, column = 1)

        #Buttons
        # command= parameter links button to method (event handler)
        tk.Button(self.root, text = "ADD", command = self.add).grid(row = 2, column = 2)
        tk.Button(self.root, text = "VIEW", command= self.view).grid(row =4, column =2)
        tk.Button(self.root, text = "DELETE", command = self.delete).grid(row = 6, column =2)
        tk.Button(self.root, text = "UPDATE", command = self.update).grid(row = 8, column =2)
        tk.Button(self.root, text = "LIST_ALL", command = self.list_all).grid(row = 10, column =2)

        #output box
        # Text widget - multiline output display area
        self.output = tk.Text(self.root,height=20,width = 60)
        self.output.grid(row = 18, columnspan = 20, pady = 10)  # Spans multiple columns

    def self_clear_entries(self):
        # Clear all input fields after successful operation
        # delete(0, tk.END) removes all text from Entry widget
        self.id.delete(0,tk.END)
        self.name.delete(0,tk.END)
        self.age.delete(0,tk.END)
        self.position.delete(0,tk.END)
        self.department.delete(0,tk.END)
        self.salary.delete(0,tk.END)
        self.update_fields.delete(0,tk.END)
        self.update_field_values.delete(0,tk.END)

    #Button functions
    def add(self):
        # Add new employee with input validation
        try :
            # Create Employee object from entry fields
            emp = Employee(int(self.id.get()),           # Convert ID to int
                           self.name.get(),               # Get name string
                           int(self.age.get()),           # Convert age to int
                           self.position.get(),           # Get position
                           self.department.get(),         # Get department
                           int(self.salary.get()))        # Convert salary to int
            if self.system.add_employees(emp):            # Try adding to system
                messagebox.showinfo("Added !", "Employee details added successfully !")
                self.self_clear_entries()  # Clear form after successful add
            else:
                messagebox.showwarning("Error !","Please enter all the details correctly !")
        except Exception as e:
            # Catch any errors (invalid integers, missing fields)
            messagebox.showerror("Error !",str(e))  # Show error message

    def view(self):
        # View single employee details
        emp = self.system.get_employees(int(self.id.get()))  # Get employee by ID
        self.output.delete(1.0, tk.END)  # Clear output box (from line 1, char 0 to end)
        self.output.insert(tk.END, str(emp) if emp else "Employee ID not found !")  # Display result

    def delete(self):
        # Delete employee with confirmation
        try:
            emp = self.system.delete_employees(self.id.get())  # Delete by ID
            if emp :
                messagebox.showinfo("Deleted ","Employee details deleted successfully !")
            else:
                messagebox.showwarning("Error !","Please enter the  valid id.")
        except Exception as e :
            messagebox.showerror("Error !", str(e))

    def update(self):
        # Update multiple employee fields at once (KEY FEATURE)
        try:
            Emp_id = int(self.id.get())  # Get employee ID
            field_input = self.update_fields.get()        # Get "Name,Age" string
            value_input = self.update_field_values.get()  # Get "John,30" string
            
            # Split comma-separated strings into lists
            fields = [f.strip() for f in field_input.split(",")]    # ['Name', 'Age']
            values = [v.strip() for v in value_input.split(",")]    # ['John', '30']

            if len(fields) != len(values):
                # Mismatch between number of fields and values
                messagebox.showerror("Error !","Enter the same number of fields and values !")

            # Convert numeric fields to integers
            for i in range(len(fields)):
                if fields [i] in ["Age", "Salary"]:
                    values[i] = int(values[i])  # Convert string to int

            # Create dictionary from field names and values
            update_data = dict(zip(fields, values))  # {'Name': 'John', 'Age': 30}

            # Call update with unpacked dictionary
            success = self.system.update_employees(Emp_id, **update_data)

            if success :
                messagebox.showinfo("update !", "Employee details update successfully !")
            else:
                messagebox.showwarning("Error !","Update Failed !")
        except Exception as e:
            messagebox.showerror("Error !", str(e))

    def list_all(self):
        # List all employees in output box
        self.output.delete(1.0,tk.END)  # Clear output
        for emp in self.system.list_all_employees():  # Loop through all employees
            self.output.insert(tk.END, str(emp) + "\n" + "_" * 40 + "\n")  # Display with separator

# Main execution
if __name__ == "__main__":
    root = tk.Tk()  # Create main window
    App = EMS_GUI(root)  # Initialize GUI application
    root.mainloop()  # Start event loop (keeps window open)

# EXAMPLE USAGE:
# 1. Add Employee: Fill all fields, click ADD
# 2. View Employee: Enter ID, click VIEW
# 3. Delete Employee: Enter ID, click DELETE
# 4. Update Multiple Fields:
#    - Enter ID: 1
#    - Fields: "Name,Age,Salary"
#    - Values: "John Doe,35,75000"
#    - Click UPDATE
# 5. List All: Click LIST_ALL to see all employees







