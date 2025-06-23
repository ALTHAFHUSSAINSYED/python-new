# Assignment 2: Bank Account Management
'''
Create a class BankAccount
Instance variables: account_holder, balance
Class variable: bank_name
Create a method deposit() and display_account()
Create 2 accounts, deposit money, and print details.
'''
class BankAccount:
    bank_name = "SBI BANK"
    def __init__(self,account_holder,balance):
        self.account_holder = account_holder
        self.balance = balance
    def deposit_money(self,amount):
        self.amount = amount
        self.balance += amount

    def display_account(self):
        print(f"Bank : {self.bank_name}\nAccount Holder : {self.account_holder}\nAmount Deposited :{self.amount}\nBalance : {self.balance}")
customer_1 = BankAccount("RAVI",100)
customer_1.deposit_money(int(input("Enter the amount = $")))
customer_1.display_account()
print()
customer2 = BankAccount("RAHUL",200)
customer2.deposit_money(int(input("Enter the amount = $")))
customer2.display_account()