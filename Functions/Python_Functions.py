'''
CONCEPT: Functions in Python - Complete Guide
==============================================
ANALOGY: Think of a function as a vending machine - you put in inputs (coins/parameters),
it processes them internally, and gives you an output (snack/return value). You can use
the same machine repeatedly without knowing how it works inside!

FUNCTION STRUCTURE:
==================
1. FUNCTION DEFINITION (declaration) - Creating the function with 'def' keyword
2. FUNCTION CALL - Using/executing the function

SYNTAX:
def function_name(parameters):  # Definition with 'def' keyword
    # Code block to execute
    return result  # Optional return statement

function_name(arguments)  # Function call with actual values

EXAMPLE:
def greet(name):  # 'name' is PARAMETER (placeholder)
    return "Hello," + name
print(greet("Althaf"))  # "Althaf" is ARGUMENT (actual value)
Output: Hello,Althaf

KEY DIFFERENCE:
- PARAMETER: Variable in function definition (name)
- ARGUMENT: Actual value passed when calling ("Althaf")
'''

# EXAMPLE 1: Function with parameter and return value
def greet(name):  # name is PARAMETER (placeholder for value)
    return "Hello," + name  # Concatenate "Hello," with the name parameter
print(greet("Althaf"))  # "Althaf" is ARGUMENT (actual value passed)
# Output: Hello,Althaf

# EXAMPLE 2: Function with default parameter
#eg_2
def wishes(names = "Guest"):  # Parameter with DEFAULT value "Guest"
    print("Hi, How are you?")  # Simple greeting message
print(wishes())  # Call without argument → uses default "Guest"
# Output: Hi, How are you?
#         None (because function doesn't return anything, just prints)

'''
TYPES OF ARGUMENTS IN PYTHON
=============================

1. POSITIONAL ARGUMENTS
   - Order matters! Each argument fills parameters by position
   - Number of arguments MUST match number of parameters
   - Example: wishes("Althaf", 20) → name="Althaf", age=20
'''

# POSITIONAL ARGUMENTS EXAMPLE
def wishes(name,age):  # Two parameters: name and age
    print(f"Hi My Name is {name},I am {age} old")

wishes("Althaf",20)  # Correct: "Althaf" → name, 20 → age
# If you swap: wishes(20, "Althaf") → Output: "Hi My Name is 20, I am Althaf old" (Wrong!)

'''
2. KEYWORD ARGUMENTS
   - Use parameter names explicitly: name="value"
   - Order doesn't matter because you specify which parameter
   - More readable and prevents position errors
   - Example: wishes(age=20, name="Althaf") → works correctly!
'''

# KEYWORD ARGUMENTS EXAMPLE
def wishes(name,age):  # Same function definition
    print(f"Hi, My name is {name} and I am {age} old")

wishes(name="Althaf",age=20)  # Explicit parameter names → order-independent
# Can also write: wishes(age=20, name="Althaf") → same result!

'''
3. DEFAULT ARGUMENTS
   - Parameters with default values in function definition
   - Used when no argument is provided during function call
   - Syntax: def function(param=default_value)
   - NEW arguments override defaults when provided
   - Example: def wishes(name="Althaf", age=20)
             wishes() → uses defaults: "Althaf", 20
             wishes("Rajesh", 23) → overrides: "Rajesh", 23
'''

# DEFAULT ARGUMENTS EXAMPLE
def wishes(name = "Althaf",age = 20):  # DEFAULT arguments defined
    print(f"Hi, My name is {name} and I am {age} old")

wishes("Rajesh",23)  # NEW arguments → overwrite defaults
# Output: Hi, My name is Rajesh and I am 23 old

'''
4. VARIABLE-LENGTH ARGUMENTS (*args and **kwargs)
   ===============================================
   
   A) *args (Arbitrary Positional Arguments)
      - Allows any number of positional arguments
      - Collected as a TUPLE
      - Use single asterisk * before parameter name
      - Example: def addition(*numbers) → can pass addition(1,2,3,4,5,...)
      
   B) **kwargs (Arbitrary Keyword Arguments)
      - Allows any number of keyword arguments
      - Collected as a DICTIONARY (key-value pairs)
      - Use double asterisk ** before parameter name
      - Example: def info(**data) → info(Name="Althaf", Age=20, ...)
'''

# *ARGS EXAMPLE - Variable-length positional arguments
def addition(*numbers):  # *numbers collects all arguments as tuple
    result = sum(numbers)  # sum() built-in function adds tuple elements
    # numbers might be (23, 24, 2, 8) as a tuple
    print("Sum :",result)

addition(23,24,2,8)  # Can pass any number of arguments!
# Output: Sum : 57 (23+24+2+8)

'''
**KWARGS EXAMPLE - Variable-length keyword arguments
Dictionary: Data stored as key-value pairs
Example: {"Name": "Althaf", "Age": 20, "Class": "10th"}
'''

def info(**kwargs):  # **kwargs collects keyword arguments as dictionary
    # kwargs might be {"Name": "Althaf", "Age": 20, "School": "Govt School", ...}
    for key, value in kwargs.items():  # .items() returns key-value pairs
        print(f"{key} : {value}")  # Format and print each pair

info(Name = "Althaf", Age = 20, School = "Govt School", Location = "NRT")
# Multiple keyword arguments → stored in dictionary

# Output:
# Name : Althaf
# Age : 20
# School : Govt School
# Location : NRT







