# concept definitions of python.

"""
Indexing : - It is a process of accessing individual characters or elements of an
example like strings,List,Tuple e.t.c with the help of positional values called indexing.
syntax = variable name [index value]

Negative Indexing : - It is also similar to Indexing but in Negative indexing the start
index value starts from -1. it means we can access individual elements from right to left
which is in a reverse order.
syntax = variable name [-1]

Slicing :- It is process of printing or accessing a pert of combined elements or characters
of a string,List,tuple with the help of start index and stop index values.
syntax = variable name [start index value : stop index value : (optional) step]

Negative slicing :- It is also similar to slicing but in negative slicing the start index
value starts from -1. it means we can access set of elements from right to left, which is in
a reverse order.
syntax = variable name [last index value -1 : first index value 0: (optional)step]

GIL : - GIL means "GLOBAL INTERPRETER LOCK" The GIL is a mutex(Lock) inside the CPython
interpreter that ensures only one thread at a time executes Python bytecode.
You can still create and use multiple threads in Python—for example, three threads
running three different functions—but the GIL serializes their execution of Python
code, so they take turns rather than truly running in parallel.
Its primary purpose is to simplify and safeguard CPython’s memory management
(especially its reference‑counting allocator) by preventing concurrent access to
internal data structures. During many blocking I/O operations, the GIL is released,
allowing other threads to run, which makes multi‑threading effective for I/O‑bound
tasks even though CPU‑bound threads remain serialized.

Cpython : - CPython is the standard, C‑based implementation of Python that manages
objects’ lifetimes using a reference‑counting allocator, in which each object tracks
how many references point to it and is immediately freed when that count drops to zero.
To keep this fast and safe without sprinkling locks throughout every allocation and
deallocation, CPython employs the Global Interpreter Lock (GIL)—a single mutex(Lock) that
ensures only one thread at a time can execute Python bytecode (and thus update reference
counts).This combination gives deterministic, low‑overhead memory management for most
use cases, while a secondary cycle‑detecting garbage collector handles rare reference
cycles that pure reference counting can’t reclaim.

PEP :- PEP stands for Python Enhancement Proposal.It’s a design document providing
information to the Python community or proposing new features, processes, or
environment changes.
A PEP is how new features or improvements are proposed and discussed in the Python language.
PEPs serve as blueprints for Python’s development.
There are different types:
Standards Track PEPs: Propose new features or implementation changes.
Informational PEPs: Provide guidelines or general information.
Process PEPs: Suggest changes to Python development processes.
Example:
PEP 8: Style guide for Python code:
PEP 8 is the official style guide for writing readable, consistent Python code.
It covers conventions on indentation, naming, line length, imports,
whitespace, comments, and more.
Key Guidelines & Examples:
1.Indentation:
Use 4 spaces per indentation level.
Never mix tabs and spaces.
2.Maximum Line Length
Limit all lines to 79 characters (docstrings/comments: 72).
Break long expressions with Python’s implied line‑continuation inside parentheses.
ex: # Good (wrapped inside parentheses)
total = (
    first_variable
    + second_variable
    - third_variable
)
# Bad (over 79 chars)
total = first_variable + second_variable - third_variable + fourth_variable - fifth_variable
3.Blank Lines:
Two blank lines between top‑level definitions (e.g., functions, classes).
One blank line between methods inside a class or between logical sections.
ex:
class MyClass:
    def method_one(self):
        ...

    def method_two(self):
        ...
4.Imports :
Always place imports at the top of the file.
Group into three sections, in order, with a blank line between each:
Standard library
Related third‑party
Local application/library.
ex:
import os
import sys
                        #blank line # three imports three sections.
import requests

from mypackage import utils

5.Naming Conventions:
Modules, variables, functions: lower_case_with_underscores
Classes: CapWords
Constants: ALL_CAPS_WITH_UNDERSCORES
ex:
MAX_RETRIES = 5 #Constants

def fetch_data_from_api(url): #def function
    ...

class DataProcessor: # Class.
    ...

6.Whitespace:
Avoid extra spaces:
Correct: spam(ham[1], {eggs: 2})
Incorrect: spam( ham[ 1 ], { eggs: 2 } )
# Good
x = 1
y = x * 2 + 5
# Bad
x=1
y=x*2+5

PEP 484: Introduced type hints :
PEP 484 is a Python Enhancement Proposal that introduced a standard syntax for type
hints (or type annotations) in Python. Type hints allow developers to explicitly
declare the expected data types of function arguments, return values, and variables.
This helps with code readability, static analysis, and tooling, but it does not enforce
types at runtime.
PEP 484 introduced type hints to Python, enabling optional static typing through
annotations for variables, function parameters, and return types.
def add(x: int, y: int) -> int:
    return x + y
This tells both humans and tools that x and y should be integers, and the function
returns an integer.

PIP : PIP stands for "Pip Installs Packages" or "Pip Installs Python". It is the default
package manager for Python, and it allows you to easily install, upgrade, and manage
libraries and dependencies that are written in Python. PIP helps you work with packages
from the Python Package Index (PyPI), which is the official repository for Python software.
PIP allows you to download and install Python libraries and frameworks from PyPI or
other sources.
Version management: PIP allows you to install specific versions of packages or to
upgrade to newer versions of installed libraries.
Uninstallation of packages: You can also use PIP to remove installed packages from
your environment.
replicate python virtual environment by :
pip freeze command -> freezes all packages of python.
pip freeze > requirements.txt
This lists installed packages and their versions in a format that can be used to
recreate the environment using a requirements.txt file.
pip install -r requirements.txt
we can replicate a new environment through this process.
"""