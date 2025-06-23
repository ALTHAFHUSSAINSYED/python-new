'''
2. BankAccount Class:
Create a class BankAccount with private attributes accountNumber and balance.
Write setter methods set_account_number() and set_balance().
Add methods to deposit and withdraw money.
Ensure balance can't be set directly, only modified by deposit/withdrawal.
'''

class BankAccount:
    def __init__(self):
        self.__accountNumber = None
        self.__balance = 0

    def set_account_number(self, accountNumber):
        self.__accountNumber = accountNumber

    def set_balance(self, balance):
        # Spec asked for a setter, but direct setting isn’t allowed:
        raise AttributeError("Balance cannot be set directly. Use deposit() or withdraw() instead.")

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
        return self.__balance


# Demonstration
if __name__ == "__main__":
    acc = BankAccount()
    acc.set_account_number(378901000010)
    print("Initial balance:", acc.get_balance())       # → 0
    print("After deposit:", acc.deposit(1000))         # → 1000
    print("After withdrawal:", acc.withdraw(200))      # → 800


