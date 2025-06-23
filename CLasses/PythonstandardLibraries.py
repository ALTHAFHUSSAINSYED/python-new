# Python standard libraries :
'''

#Python standard libraries : The Python Standard Library is a collection of modules and
packages that come bundled with Python.
Types/Categories:
Operating System Interaction: os, sys, shutil
File and Directory Access: os.path, glob, pathlib
Data Types and Algorithms: collections, array, heapq
Internet Data Handling: urllib, http, json, xml
Date and Time: datetime, calendar, time
Math and Numbers: math, decimal, fractions, random
Text Processing: re, string, textwrap
Testing and Debugging: unittest, doctest, pdb
Data Persistence: pickle, shelve, sqlite3

#predefined utilities : Predefined utilities are built-in or library-provided functions,
classes, or modules that simplify coding by offering commonly used functionality out of
the box.
Type	               Example	              Description
Built-in function	   len()	              Returns length of an object
Standard module	       math.sqrt(9)	          Calculates square root using the math module
Class	               dict(), list()	      Predefined data structure utilities
Exception class	       ValueError, TypeError  Predefined for common error types
Utility function	   sorted(), sum()	      Helps with quick data processing

#Module :A module is a single .py file containing Python code (functions, classes,
variables, etc.). You can import modules to reuse their functionality.
EX:-
# mymodule.py
def greet(name):
    return f"Hello, {name}!"

You import it like:

import mymodule
print(mymodule.greet("Alex"))
#output :- Hello Alex

Modules can be:
Built-in (e.g., math, os, sys)
User-defined (your own .py files)
Third-party (e.g., requests, flask)

#Packages : A package is a directory that contains a special __init__.py file and one or
more modules.It helps in organizing related modules together.
Ex: -
mypackage/
    __init__.py
    module1.py
    module2.py
There are standard packages (like email, http, xml from the standard library) and
third-party packages (like numpy, pandas, requests) which you install using pip.

'''
def greet(name):
    return f"Hello,{name}"

def add(a,b):
    return a+b
