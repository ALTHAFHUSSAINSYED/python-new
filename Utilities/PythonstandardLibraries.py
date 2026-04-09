"""
CONCEPT: Python Standard Library Overview and Module System
Comprehensive explanation of Python's built-in libraries, modules, and packages.
Think of understanding Python's built-in toolbox and how to organize code.

ANALOGY: Python Standard Library is like a Swiss Army knife that comes with Python -
pre-loaded tools (modules) for common tasks. Modules are individual tools, packages
are toolboxes organizing related tools together.

KEY CONCEPTS:
- Standard Library: Built-in modules that come with Python (no installation needed)
- Module: Single .py file with reusable code
- Package: Folder containing multiple modules with __init__.py file
- Predefined utilities: Ready-to-use functions/classes (len(), sorted(), etc.)
"""

# Python standard libraries :
'''

#Python standard libraries : The Python Standard Library is a collection of modules and
packages that come bundled with Python.
Types/Categories:
Operating System Interaction: os, sys, shutil  # File operations, system commands
File and Directory Access: os.path, glob, pathlib  # Path manipulation, file searching
Data Types and Algorithms: collections, array, heapq  # Advanced data structures
Internet Data Handling: urllib, http, json, xml  # Web requests, data formats
Date and Time: datetime, calendar, time  # Time operations, date calculations
Math and Numbers: math, decimal, fractions, random  # Mathematical operations
Text Processing: re, string, textwrap  # Regular expressions, string utilities
Testing and Debugging: unittest, doctest, pdb  # Test frameworks, debugging tools
Data Persistence: pickle, shelve, sqlite3  # Saving/loading data, database

#predefined utilities : Predefined utilities are built-in or library-provided functions,
classes, or modules that simplify coding by offering commonly used functionality out of
the box.
Type	               Example	              Description
Built-in function	   len()	              Returns length of an object (no import needed)
Standard module	       math.sqrt(9)	          Calculates square root using the math module
Class	               dict(), list()	      Predefined data structure utilities
Exception class	       ValueError, TypeError  Predefined for common error types
Utility function	   sorted(), sum()	      Helps with quick data processing

#Module :A module is a single .py file containing Python code (functions, classes,
variables, etc.). You can import modules to reuse their functionality.
EX:-
# mymodule.py  ← This is a module file
def greet(name):
    return f"Hello, {name}!"

You import it like:

import mymodule  # Import the module
print(mymodule.greet("Alex"))  # Access function using module.function_name
#output :- Hello Alex

Modules can be:
Built-in (e.g., math, os, sys)  # Comes with Python
User-defined (your own .py files)  # Custom modules you create
Third-party (e.g., requests, flask)  # Installed via pip

#Packages : A package is a directory that contains a special __init__.py file and one or
more modules.It helps in organizing related modules together.
Ex: -
mypackage/  ← This is a package (folder with __init__.py)
    __init__.py  ← Makes this directory a package
    module1.py  ← Module inside package
    module2.py  ← Another module

Usage:
from mypackage import module1  # Import specific module from package
module1.some_function()  # Use function from module1
'''

def greet(name):  # Example function in this module
    return f"Hello,{name}"  # Return formatted greeting string

def add(a,b):  # Example function for addition
    return a+b  # Return sum of two numbers
