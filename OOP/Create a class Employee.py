'''
CONCEPT: Class Variables for Shared Data
=========================================
ANALOGY: Think of employees in a company:
- company_name (class variable) = The company they ALL work for (shared)
- emp_id, name, department (instance variables) = Unique to EACH employee

Real-world example:
- All employees work for "Microsoft" (company_name = shared)
- Each employee has unique ID, name, and department

This pattern is common for:
- Students in same school (school_name = class variable)
- Products from same manufacturer (brand_name = class variable)
- Cars from same dealership (dealership_name = class variable)

#📝 Assignment 5: Employee Records
'''
'''
Create a class Employee
Instance variables: emp_id, name, department
Class variable: company_name
Create 3 employee objects and display their info using a method show_employee()
'''
class Employee:  # Employee class demonstrating class vs instance variables
    company_name = "Atos Syntel"  # Class variable - shared by ALL Employee objects
    # Defined at class level (not in __init__)
    # ANALOGY: Company headquarters building - all employees belong to same company
    # If company changes name, one update affects ALL employees
    
    def __init__(self,emp_id,name,department):  # Constructor for instance variables
        self.emp_id = emp_id  # Instance variable - unique employee ID
        self.name = name  # Instance variable - unique employee name
        self.department = department  # Instance variable - unique department
        # ANALOGY: Each employee's personal ID card info (unique to them)
        
    def show_employee(self):  # Method to display employee information
        print(f"Company : {self.company_name}\nEmployee ID: {self.emp_id}\nName : {self.name}\nDepartment : {self.department}")
        # self.company_name accesses class variable (same for all employees)
        # self.emp_id, self.name, self.department access instance variables (unique)

emp1= Employee(1789012,"Karthik","Cloud")  # Create first employee
# Instance variables: emp_id=1789012, name="Karthik", department="Cloud"
emp2 = Employee(7901237,"Rajesh","Networking")  # Create second employee
# Instance variables: emp_id=7901237, name="Rajesh", department="Networking"
emp3 = Employee(8015220,"Jack","Testing")  # Create third employee
# Instance variables: emp_id=8015220, name="Jack", department="Testing"
# All 3 employees share company_name="Atos Syntel" (class variable)

emp1.show_employee()  # Display first employee
# Output: Company: Atos Syntel (class variable) + unique emp1 details
print()  # Blank line separator
emp2.show_employee()  # Display second employee
# Output: Company: Atos Syntel (class variable) + unique emp2 details
print()  # Blank line separator
emp3.show_employee()  # Display third employee
# Output: Company: Atos Syntel (class variable) + unique emp3 details
print()  # Blank line separator

# Demonstration of class variable behavior:
# Employee.company_name = "New Company"  # Changes company name for ALL employees
# emp1.show_employee() → would now show "New Company"
# emp2.show_employee() → would also show "New Company"
# emp3.show_employee() → would also show "New Company"
# ONE change affects ALL objects - that's the power of class variables!