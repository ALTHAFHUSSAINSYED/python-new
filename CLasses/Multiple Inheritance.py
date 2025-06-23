'''
Multiple Inheritance:
Create a class Person with private attributes name and age, and a method introduce().
Create a class Employee with private attribute salary and a method work().
Create a derived class Manager that inherits from both Person and Employee. Add a method manage().
Demonstrate how the Manager class can access methods from both Person and Employee.
'''

class Person:
    def __init__(self,name,age):
        self.__name = name
        self.__age = age
    def introduce(self):
        return f"Hi My name is : {self.__name} and am {self.__age} years old."
    def get_name(self):
        return self.__name
    def get_age(self):
        return self.__age
class Employee:
    def __init__(self,salary):
        self.__salary = salary
    def work(self):
        return f"I am working as techie and my salary is {self.__salary}"
    def get_salary(self):
        return self.__salary
class Manager(Person,Employee):
    def __init__(self,name,age,salary):
        Person.__init__(self,name,age)
        Employee.__init__(self,salary)
    def manage(self):
        return f"I am manager I will manage\nemployee Name :{self.get_name()}\nAnd his Age : {self.get_age()}\nAnd his salary is : {self.get_salary()} "
m = Manager("John",28,40000)
print(m.introduce())
print(m.work())
print(m.manage())