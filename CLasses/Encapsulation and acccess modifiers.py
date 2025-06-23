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
class ATM:
    def __init__(self, Account_holder, Balance):
        self._Account_holder = Account_holder  # Protected
        self.__Balance = Balance              # Private

    def deposit(self, amount):
        if amount >= 1:
            self.__Balance += amount
            print(f"Deposited: ${amount}")
        else:
            print("Deposit must be at least $1")

    def withdraw(self, amount):
        if 0 < amount <= self.__Balance:
            self.__Balance -= amount
            print(f"Withdrawn: ${amount}")
        else:
            print("Insufficient funds or invalid withdrawal amount!")

    def get_balance(self):
        return self.__Balance

# --- Usage ---
person = ATM("Ravi", 1000)
person.deposit(200)
person.withdraw(100)

print("\nAccount Holder:", person._Account_holder) # ✅ Protected
# print(person.__Balance) # ❌ Private
print("Balance via method:", person.get_balance()) # ✅ Encapsulated access
print("Balance via name mangling:", person._ATM__Balance) #😬Technically possible but discouraged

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
class MyClass:
    def __init__(self):
        self.name = "Public Member"

obj = MyClass()
print(obj.name)  # Accessible everywhere

'''
2. Protected Members
Definition: Members that should only be accessed within the class and its subclasses.
Syntax: One underscore prefix (_member).
Note: Python does not enforce this; it's a convention to indicate "protected" status.
'''
class MyClass:
    def __init__(self):
        self._status = "Protected Member"

class SubClass(MyClass):
    def show_status(self):
        print(self._status)  # Accessible in subclass

obj = SubClass()
obj.show_status()           # Output: Protected Member
print(obj._status)          # Still accessible (but discouraged)

'''
3. Private Members
Definition: Members that are intended to be accessed only within the class.
Syntax: Double underscore prefix (__member).
Name Mangling: Python changes the name internally to _ClassName__member to avoid accidental access.
'''
class MyClass:
    def __init__(self):
        self.__secret = "Private Member"

    def get_secret(self):
        return self.__secret

obj = MyClass()
print(obj.get_secret())     # Accessed via class method
# print(obj.__secret)       # Error: AttributeError
print(obj._MyClass__secret) # Name mangling allows access (not recommended)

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