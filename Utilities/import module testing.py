"""
CONCEPT: Module Import Testing
Tests importing custom module (PythonstandardLibraries.py) and using its functions.
Think of validating that custom modules can be imported and their functions work correctly.

ANALOGY: Like testing a library you built - after creating functions in a separate file,
you import it here to verify those functions can be called and work as expected.

REQUIREMENT: Requires PythonstandardLibraries.py to exist with add() and greet() functions.
"""

import PythonstandardLibraries  # Import custom module (PythonstandardLibraries.py must be in same directory)

print(PythonstandardLibraries.add(2,4))  # Call add() function from imported module
#output = 6  # Expected: 2 + 4 = 6

print(PythonstandardLibraries.greet("Althaf"))  # Call greet() function from imported module
#output = Hello,Althaf  # Expected: formatted greeting with name
