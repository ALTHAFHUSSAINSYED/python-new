#📝 Assignment 5: Employee Records
'''
Create a class Employee
Instance variables: emp_id, name, department
Class variable: company_name
Create 3 employee objects and display their info using a method show_employee()
'''
class Employee:
    company_name = "Atos Syntel"
    def __init__(self,emp_id,name,department):
        self.emp_id = emp_id
        self.name = name
        self.department = department
    def show_employee(self):
        print(f"Company : {self.company_name}\nEmployee ID: {self.emp_id}\nName : {self.name}\nDepartment : {self.department}")
emp1= Employee(1789012,"Karthik","Cloud")
emp2 = Employee(7901237,"Rajesh","Networking")
emp3 = Employee(8015220,"Jack","Testing")
emp1.show_employee()
print()
emp2.show_employee()
print()
emp3.show_employee()
print()