'''
CONCEPT: Encapsulation and Access Modifiers in Python
======================================================
ANALOGY: Think of encapsulation like a safe deposit box at a bank:
- Private (__variable) = Items inside locked safe (only accessible through bank teller)
- Protected (_variable) = Items in secure area (family members can access)
- Public (variable) = Items on your desk (everyone can see and touch)

Encapsulation = Bundling data + methods in a class AND controlling access to that data

Why Use Encapsulation?
1. Protect data from accidental modification
2. Control how data is read/modified (validation)
3. Hide implementation details
4. Make code more maintainable

Access Modifiers (Python conventions):
1. Public: variable → accessible everywhere
2. Protected: _variable → accessible in class and subclasses (convention only)
3. Private: __variable → name mangled to _ClassName__variable (stronger hiding)
'''

# Encapsulation and access modifier:

'''

Encapsulation : Encapsulation is the practice of binding data (attributes) and the
methods (functions) that operate on that data within a single class, and restricting
direct access to some of the object's components.
It helps enforce data hiding and keeps internal object state safe from unintended
or harmful changes.

🧠 Why Use Encapsulation?
Protect internal data from direct access.
Control how data is read/modified using getter and setter methods.
Increase code maintainability and modularity.
Hide unnecessary implementation details (abstraction).
'''

#EX :- ATM Money withdrawal  program
class ATM:  # ATM class demonstrating encapsulation
    def __init__(self, Account_holder, Balance):  # Constructor
        self._Account_holder = Account_holder  # Protected attribute (one underscore)
        # ANALOGY: Account holder name in secure bank records (family can access)
        self.__Balance = Balance              # Private attribute (double underscore)
        # ANALOGY: Balance locked in safe (only accessible through bank teller methods)
        # Name mangling: becomes _ATM__Balance

    def deposit(self, amount):  # Public method to deposit money
        if amount >= 1:  # Validation - encapsulation controls how data is modified
            self.__Balance += amount  # Modify private balance through method
            print(f"Deposited: ${amount}")
            # ANALOGY: Bank teller verifies amount before adding to safe
        else:
            print("Deposit must be at least $1")  # Reject invalid deposits
            # ANALOGY: Bank teller rejects deposits less than $1

    def withdraw(self, amount):  # Public method to withdraw money
        if 0 < amount <= self.__Balance:  # Validation - check sufficient funds
            self.__Balance -= amount  # Subtract from private balance
            print(f"Withdrawn: ${amount}")
            # ANALOGY: Bank teller checks balance before giving money from safe
        else:
            print("Insufficient funds or invalid withdrawal amount!")  # Reject invalid withdrawals
            # ANALOGY: Bank teller denies request if not enough money or invalid amount

    def get_balance(self):  # Getter method - controlled access to private data
        return self.__Balance  # Return balance without allowing direct modification
        # ANALOGY: Bank teller shows balance on screen (read-only, can't modify directly)

# --- Usage ---
person = ATM("Ravi", 1000)  # Create ATM account with initial balance
person.deposit(200)  # Add $200: balance becomes $1200
person.withdraw(100)  # Remove $100: balance becomes $1100

print("\nAccount Holder:", person._Account_holder) # ✅ Protected - accessible (convention)
# ANALOGY: Asking for account holder name (not strictly forbidden)

# print(person.__Balance) # ❌ Private - causes AttributeError
# ANALOGY: Trying to open safe directly - not allowed!

print("Balance via method:", person.get_balance()) # ✅ Encapsulated access (proper way)
# ANALOGY: Asking bank teller for balance (official channel)

print("Balance via name mangling:", person._ATM__Balance) #😬Technically possible but discouraged
# ANALOGY: Sneaking into bank vault (technically possible but breaks security rules)
# Name mangling: __Balance becomes _ATM__Balance (Python's way of making it "private")

'''
access modifiers are used to define the visibility or accessibility of class members 
(attributes and methods). Although Python doesn’t enforce strict access control 
like some other languages.it follows convention-based access control.

Types of Access Modifiers in Python:

1.Public
2.Protected
3.Private
'''
'''
1. Public Members
Definition: Members that can be accessed from anywhere (inside or outside the class).
Syntax: No underscore prefix.
'''
class MyClass:  # Class demonstrating public member
    def __init__(self):  # Constructor
        self.name = "Public Member"  # Public attribute (no underscore)
        # ANALOGY: Name tag on your shirt - everyone can see it

obj = MyClass()  # Create object
print(obj.name)  # Accessible everywhere - no restrictions
# ANALOGY: Anyone can read your name tag

'''
2. Protected Members
Definition: Members that should only be accessed within the class and its subclasses.
Syntax: One underscore prefix (_member).
Note: Python does not enforce this; it's a convention to indicate "protected" status.
'''
class MyClass:  # Class demonstrating protected member
    def __init__(self):  # Constructor
        self._status = "Protected Member"  # Protected attribute (one underscore)
        # ANALOGY: Family photo album - meant for family (class and subclasses), but not locked

class SubClass(MyClass):  # Subclass inheriting from MyClass
    def show_status(self):  # Method to access protected member
        print(self._status)  # Accessible in subclass (inheritance)
        # ANALOGY: Child can see family photo album

obj = SubClass()  # Create subclass object
obj.show_status()           # Output: Protected Member (proper access through method)
print(obj._status)          # Still accessible (but discouraged) - Python doesn't enforce
# ANALOGY: Outsider CAN see family album, but it's impolite (convention, not rule)

'''
3. Private Members
Definition: Members that are intended to be accessed only within the class.
Syntax: Double underscore prefix (__member).
Name Mangling: Python changes the name internally to _ClassName__member to avoid accidental access.
'''
class MyClass:  # Class demonstrating private member
    def __init__(self):  # Constructor
        self.__secret = "Private Member"  # Private attribute (double underscore)
        # ANALOGY: Diary locked in safe - only you (class) should access
        # Name mangling: becomes _MyClass__secret

    def get_secret(self):  # Public method to access private data
        return self.__secret  # Class can access its own private members
        # ANALOGY: You can read your own diary

obj = MyClass()  # Create object
print(obj.get_secret())     # Accessed via class method (proper way)
# print(obj.__secret)       # Error: AttributeError - can't access directly
# ANALOGY: Trying to open someone's locked safe - fails!
print(obj._MyClass__secret) # Name mangling allows access (not recommended)
# ANALOGY: Cracking the safe combination (technically possible but wrong)

'''
| Feature           | **Encapsulation**                                      | **Abstraction**                                             |
|------------------|--------------------------------------------------------|-------------------------------------------------------------|
| **Definition**    | Hiding **internal state** and requiring access through methods | Hiding **implementation details** and showing only what’s necessary |
| **Goal**          | Protect internal data from outside interference        | Simplify complexity by exposing only essential behavior     |
| **Access Level**  | Done using **private/protected members**               | Done using **methods and interfaces**                       |
| **Focus**         | **How** things are stored or handled                   | **What** operations are available                           |

🧩 How Encapsulation Is Used Here:
The balance is stored in __Balance (a private variable).
Users can’t directly access or modify the balance from outside.
This protects the integrity of the balance data.

# print(person.__Balance)   # ❌ Access denied
print(person.get_balance()) # ✅ Access via method (controlled)

🎭 How Abstraction Is Used Here:
The user doesn’t know or care how balance is updated inside deposit() or withdraw().
They just call simple methods like:
person.deposit(100)
person.withdraw(50)
These methods abstract away the logic (e.g., validation, error messages) from the user.

🧠 Real-World Analogy:
Encapsulation = ATM machine’s internal circuit board is locked inside — users can’t touch it.

Abstraction = ATM screen shows you buttons like “Withdraw” or “Check Balance” — 
you don’t need to know how it works inside.


🔒 Why Access Modifiers Are Not Strictly Enforced in Python
Python Philosophy
Python follows the principle of:
“We are all consenting adults here.”
This means Python trusts the developer to follow conventions rather than enforcing rules 
rigidly like Java or C++. Instead of true access restriction, Python provides naming 
conventions to signal intent.
Key Points:
Python doesn’t stop you from accessing _protected or __private members.
These modifiers are suggestions, not enforced restrictions.
This makes Python more flexible, but it relies on developer discipline.

What Is Convention-Based Access Control?
In many programming languages (like Java or C++), access control is enforced strictly
by the compiler using keywords like:
* private
* protected
* public
In Python, access control is not enforced — it's based on naming conventions that 
developers are expected to follow.
Python trusts the developer to be disciplined.
You can access anything — but you're not supposed to if it starts with _ or __.
This is "we're all adults here" philosophy — unlike Java/C++ which enforce rules 
at compile-time.
Convention-based access control means Python signals access levels through naming, 
but doesn’t enforce them strictly.
It allows flexibility for developers, but requires 
self-discipline and clear documentation.
# same access modifiers can also be used for classes as well in python

⚠️ Access Modifiers Are NOT for Security
Access modifiers do not provide real security. They're meant for code organization, 
encapsulation, and preventing accidental misuse by developers — not malicious actors.

🔄 What is Name Mangling?
🔍 Definition:
Name mangling is Python’s mechanism to make private variables less accessible by 
automatically changing their name internally to include the class name.
How It Works:
If you define a variable as __secret in a class called MyClass, 
Python renames it internally to _MyClass__secret.
we can access it via object._MyClass__secret
🔐 Purpose:
It helps prevent accidental access or overriding in subclasses.
But it does not prevent deliberate access (you can still reach it with the mangled name).


'''