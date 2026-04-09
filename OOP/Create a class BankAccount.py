'''
CONCEPT: Banking System with Methods and State Modification
============================================================
ANALOGY: Think of a bank account like a piggy bank with a ledger:
- bank_name (class variable) = The bank branch (same for all accounts)
- account_holder, balance (instance variables) = Your personal account details
- deposit_money() = Putting money in (modifies balance)
- display_account() = Checking your account statement

# Assignment 2: Bank Account Management
'''
'''
Create a class BankAccount
Instance variables: account_holder, balance
Class variable: bank_name
Create a method deposit() and display_account()
Create 2 accounts, deposit money, and print details.
'''
class BankAccount:  # BankAccount class for managing customer accounts
    bank_name = "SBI BANK"  # Class variable - all accounts belong to same bank
    # ANALOGY: Bank headquarters name - shared by all customers
    
    def __init__(self,account_holder,balance):  # Constructor for new account
        self.account_holder = account_holder  # Instance variable - account owner's name
        self.balance = balance  # Instance variable - initial account balance
        # ANALOGY: Opening account with initial deposit
        
    def deposit_money(self,amount):  # Method to add money to account
        self.amount = amount  # Store deposited amount for display
        self.balance += amount  # Add amount to current balance
        # ANALOGY: Adding money to piggy bank - balance increases
        # balance changes based on deposit (state modification)

    def display_account(self):  # Method to show account details
        print(f"Bank : {self.bank_name}\nAccount Holder : {self.account_holder}\nAmount Deposited :{self.amount}\nBalance : {self.balance}")
        # Shows: bank name (class var), holder (instance var), deposit (instance var), balance (instance var)
        # ANALOGY: Printing account statement

customer_1 = BankAccount("RAVI",100)  # Create first account with $100 initial balance
# Instance variables: account_holder="RAVI", balance=100
customer_1.deposit_money(int(input("Enter the amount = $")))  # Deposit additional money
# User inputs amount, deposit_money() adds it to balance
customer_1.display_account()  # Show account details after deposit
# Output shows: SBI BANK (class var), RAVI (owner), deposit amount, new balance
print()  # Blank line for formatting

customer2 = BankAccount("RAHUL",200)  # Create second account with $200 initial balance
# Instance variables: account_holder="RAHUL", balance=200
customer2.deposit_money(int(input("Enter the amount = $")))  # Deposit money
customer2.display_account()  # Show account details
# Each customer has independent balance - changes to customer_1 don't affect customer2

# Key concepts demonstrated:
# 1. Class variable (bank_name) shared by all accounts
# 2. Instance variables (holder, balance) unique to each account
# 3. State modification (deposit changes balance)
# 4. Encapsulation (data + methods in one class)