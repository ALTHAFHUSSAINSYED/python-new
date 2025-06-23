import tkinter as tk
from tkinter import messagebox

class Employee:
    def __init__(self,Emp_id,Name,Age,Position,Department,Salary):
        self.Emp_id = Emp_id
        self.Name = Name
        self.Age = Age
        self.Position = Position
        self.Department = Department
        self.Salary = Salary

    def __str__(self):
        return (f"Employee_id : {self.Emp_id}\n"
                f"Name : {self.Name}\n"
                f"Age : {self.Age}\n"
                f"Position : {self.Position}\n"
                f"Department : {self.Department}\n"
                f"Salary : ${self.Salary}")

class EmployeeManagementSystem:
    def __init__(self):
        self.employees = {}

    def add_employees(self,emp):
        if emp.Emp_id in self.employees :
            return False
        self.employees[emp.Emp_id] = emp
        return True

    def get_employees(self,Emp_id):
        return self.employees.get(Emp_id,None)

    def delete_employees(self,Emp_id):
        return self.employees.pop(Emp_id,None)

    def update_employees(self,Emp_id, **kwargs):
        emp = self.employees.get(Emp_id)
        if not emp:
            return False
        for key,value in kwargs.items():
            setattr(emp,key,value)
        return True

    def list_all_employees(self):
        return list(self.employees.values())

class EMS_GUI :
    def __init__(self,root):
        self.root = root
        self.system = EmployeeManagementSystem()
        self.root.title("EMPLOYEE MANAGEMENT SYSTEM APPLICATION")

        #entries
        self.id = tk.Entry(root)
        self.name = tk.Entry(root)
        self.age = tk.Entry(root)
        self.position =tk.Entry(root)
        self.department = tk.Entry(root)
        self.salary = tk.Entry(root)
        self.update_fields = tk.Entry(root)
        self.update_field_values = tk.Entry(root)

        #setup_layout
        self.setup_layout()

    def setup_layout(self):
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

        tk.Label(self.root, text = "Fields eg : Name,Age").grid(row = 14, column =0)
        self.update_fields.grid(row = 14, column =1)

        tk.Label(self.root, text = "Values eg : Ramu,26").grid(row = 16, column =0)
        self.update_field_values.grid(row = 16, column = 1)

        #Buttons

        tk.Button(self.root, text = "ADD", command = self.add).grid(row = 2, column = 2)
        tk.Button(self.root, text = "VIEW", command= self.view).grid(row =4, column =2)
        tk.Button(self.root, text = "DELETE", command = self.delete).grid(row = 6, column =2)
        tk.Button(self.root, text = "UPDATE", command = self.update).grid(row = 8, column =2)
        tk.Button(self.root, text = "LIST_ALL", command = self.list_all).grid(row = 10, column =2)

        #output box

        self.output = tk.Text(self.root,height=20,width = 60)
        self.output.grid(row = 18, columnspan = 20, pady = 10)

    def self_clear_entries(self):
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
        try :
            emp = Employee(int(self.id.get()),
                           self.name.get(),
                           int(self.age.get()),
                           self.position.get(),
                           self.department.get(),
                           int(self.salary.get()))
            if self.system.add_employees(emp):
                messagebox.showinfo("Added !", "Employee details added successfully !")
                self.self_clear_entries()
            else:
                messagebox.showwarning("Error !","Please enter all the details correctly !")
        except Exception as e:
            messagebox.showerror("Error !",str(e))

    def view(self):
        emp = self.system.get_employees(int(self.id.get()))
        self.output.delete(1.0, tk.END)
        self.output.insert(tk.END, str(emp) if emp else "Employee ID not found !")

    def delete(self):
        try:
            emp = self.system.delete_employees(self.id.get())
            if emp :
                messagebox.showinfo("Deleted ","Employee details deleted successfully !")
            else:
                messagebox.showwarning("Error !","Please enter the  valid id.")
        except Exception as e :
            messagebox.showerror("Error !", str(e))

    def update(self):
        try:
            Emp_id = int(self.id.get())
            field_input = self.update_fields.get()
            value_input = self.update_field_values.get()
            fields = [f.strip() for f in field_input.split(",")]
            values = [v.strip() for v in value_input.split(",")]

            if len(fields) != len(values):
                messagebox.showerror("Error !","Enter the same number of fields and values !")

            for i in range(len(fields)):
                if fields [i] in ["Age", "Salary"]:
                    values[i] = int(values[i])

            update_data = dict(zip(fields, values))

            success = self.system.update_employees(Emp_id, **update_data)

            if success :
                messagebox.showinfo("update !", "Employee details update successfully !")
            else:
                messagebox.showwarning("Error !","Update Failed !")
        except Exception as e:
            messagebox.showerror("Error !", str(e))





    def list_all(self):
        self.output.delete(1.0,tk.END)
        for emp in self.system.list_all_employees():
            self.output.insert(tk.END, str(emp) + "\n" + "_" * 40 + "\n")

if __name__ == "__main__":
    root = tk.Tk()
    App = EMS_GUI(root)
    root.mainloop()







