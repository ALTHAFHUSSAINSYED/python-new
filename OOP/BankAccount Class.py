'''
CONCEPT: Encapsulation with Controlled State Modification
==========================================================
ANALOGY: Think of a bank account like a safe deposit box:
- Private __balance = money locked inside safe (can't directly grab it)
- deposit() method = only way to put money IN (like deposit slot)
- withdraw() method = only way to take money OUT (requires validation)
- set_balance() raises error = you can't magically set balance to $1 million!

This demonstrates:
1. Private attribute (__balance) that CANNOT be directly modified
2. Controlled modification through deposit/withdraw methods only
3. Business logic validation (positive amounts, sufficient funds)
4. Intentionally disabled setter to enforce business rules

2. BankAccount Class:
Create a class BankAccount with private attributes accountNumber and balance.
Write setter methods set_account_number() and set_balance().
Add methods to deposit and withdraw money.
Ensure balance can't be set directly, only modified by deposit/withdrawal.
'''

class BankAccount:  # BankAccount demonstrating controlled state modification
    def __init__(self):  # Constructor initializes empty account
        self.__accountNumber = None  # Private - account number (set later)
        self.__balance = 0  # Private - starts at zero balance
        # ANALOGY: New bank account starts empty, needs deposits to grow

    def set_account_number(self, accountNumber):  # Setter for account number
        self.__accountNumber = accountNumber  # Set account number once
        # Usually set once during account creation

    def set_balance(self, balance):  # Intentionally disabled setter!
        # Spec asked for a setter, but direct setting isn't allowed:
        raise AttributeError("Balance cannot be set directly. Use deposit() or withdraw() instead.")
        # ANALOGY: Bank teller saying "You can't just write any number in your account book!"
        # This enforces business rule: balance changes only through transactions

    def get_balance(self):  # Getter to check current balance
        return self.__balance  # Return current balance (read-only access)
        # ANALOGY: Like checking your account balance at ATM

    def deposit(self, amount):  # Method to add money to account
        if amount <= 0:  # Validation - can't deposit zero or negative
            raise ValueError("Deposit amount must be positive.")
            # ANALOGY: Bank won't accept deposit of $0 or -$100
        self.__balance += amount  # Add amount to balance
        return self.__balance  # Return new balance after deposit

    def withdraw(self, amount):  # Method to remove money from account
        if amount <= 0:  # Validation - can't withdraw zero or negative
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:  # Check for sufficient funds
            raise ValueError("Insufficient funds.")
            # ANALOGY: ATM says "Insufficient balance" when trying to withdraw too much
        self.__balance -= amount  # Subtract amount from balance
        return self.__balance  # Return new balance after withdrawal


# Demonstration
if __name__ == "__main__":  # Only runs when file executed directly
    acc = BankAccount()  # Create new account with 0 balance
    acc.set_account_number(378901000010)  # Set account number
    print("Initial balance:", acc.get_balance())       # → 0 (starts empty)
    print("After deposit:", acc.deposit(1000))         # → 1000 (add money)
    print("After withdrawal:", acc.withdraw(200))      # → 800 (remove money)
    
    # Try this and it will fail:
    # acc.set_balance(1000000)  # ❌ Raises AttributeError
    # acc.__balance = 1000000   # ❌ Won't work due to name mangling
    # This is the power of encapsulation - enforces business rules!


