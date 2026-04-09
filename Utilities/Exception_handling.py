'''
🛡️ CONCEPT: Exception Handling - Preventing Program Crashes
==============================================================
ANALOGY: Think of exception handling like a SAFETY NET for trapeze artists.
If something goes wrong (they slip), the safety net catches them instead of them crashing
to the ground. Similarly, try-except blocks catch errors before they crash your program.

REAL-WORLD COMPARISON:
- try block → Attempting a risky action (divide by user input)
- except block → Backup plan if something goes wrong (handle the error)
- else block → Success action (only runs if no errors)
- finally block → Cleanup action (always runs - close files, release resources)

KEY EXCEPTION TYPES:
✓ ZeroDivisionError - Dividing by zero
✓ ValueError - Wrong value type (int("abc"))
✓ TypeError - Wrong data type operation ("5" + 2)
✓ NameError - Variable not defined (print(x) when x doesn't exist)
✓ IndexError - List index out of range (lst[100])
✓ KeyError - Dictionary key doesn't exist (dict["missing_key"])
✓ FileNotFoundError - File doesn't exist (open("nonexistent.txt"))
✓ AttributeError - Object doesn't have attribute (5.append(3))
✓ ImportError - Module doesn't exist (import nonexistent_module)
'''

# Exception Handling in Python :
# Exception handling allows to handle runtime errors without crashing a program.
# In python exception handling we have a total of four blocks:
#-> try       : Contains code that might raise an error
#-> except    : Handles specific exceptions (error recovery code)
#-> else      : Executes only if NO exception occurs (success code)
#-> finally   : ALWAYS executes (cleanup code - close files, release connections)

# syntax :

try :
    # code that might raise errors
    pass  # Replace with risky code (division, file open, user input conversion)
except :
    # handles the exceptions or errors
    pass  # Error handling code (show message, log error, use default value)
else :
    # no exception occurs - success path
    pass  # Only runs if try block succeeds (no errors)
finally:
    # always execute the finally block whether errors occur or not
    pass  # Cleanup code (close files, release resources, final actions)

#ex program :

try :
    n = int(input("Enter the Number = "))  # Try to convert input to integer (can raise ValueError)
    result = 10/n  # Try to divide (can raise ZeroDivisionError)
except ZeroDivisionError: # Handle zero divisible error (user enters 0)
    print("You can't divisible by Zero")  # User-friendly error message
except ValueError: # Handle incorrect type (user enters "abc" instead of number)
    # Correct type but inappropriate value
    print("Enter only Positive Numbers other than zero")
else :
    # Only runs if NO exceptions occurred (both int conversion and division succeeded)
    print("Result is :",result)
finally :
    # ALWAYS runs (even if there was an error or even if else ran)
    print("Program successfully completed")

# EXAMPLE FLOW:
# Input: 0 → ZeroDivisionError caught → prints "can't divide by Zero" → finally runs
# Input: "abc" → ValueError caught → prints "Enter only Positive Numbers" → finally runs
# Input: 5 → No errors → result = 2.0 → else prints result → finally runs

'''

# In Python there are two types of errors :

* syntax errors :
-> These are errors in the structure of the code (i.e., how you write it). 
Python detects them before execution, during parsing.
ex :  if True  # -> ':' is missing in this condition
    print("Hello")

* Exceptions(Run time errors) :
-> These occur during program execution when Python encounters something it can't handle.

Exception	                        Description

NameError                         :	Variable is not defined,Happens when a variable or 
ex ;- print(x)                      function name is not defined.
Error : NameError: name 'x' is not defined

TypeError 	                      : Operation applied to an inappropriate data type
ex;- a = "5"
     b = 2
     print(a + b)
error : TypeError: can only concatenate str (not "int") to str

IndexError                        :	index out of range,Happens when you try to access 
ex;- lst = [1, 2, 3]                an index that doesn't exist in a list.
     print(lst[5])
error : IndexError: list index out of range
                               
ValueError	                      : Raised when a function gets an argument of the right 
ex;- int("abc")                     type but wrong value.
Error: ValueError: invalid literal for int() with base 10: 'abc'                     

ZeroDivisionError 	              : Division by zero,Occurs when dividing by zero.
ex;- print(10 / 0)
Error: ZeroDivisionError: division by zero

FileNotFoundError 	              : File operation on a non-existent file
ex;- open("not_there.txt")
Error : FileNotFoundError: [Errno 2] No such file or directory: 'not_there.txt'

KeyError 	                      : Dictionary key not found, Occurs when trying to access 
ex;- d = {"name": "Alice"}          a dictionary with a key that doesn’t exist.
          print(d["age"])
Error: KeyError: 'age'
                                   
AttributeError  	              : Attribute reference fails
ex;- x = 5
     x.append(3)
Error : AttributeError: 'int' object has no attribute 'append'

ImportError / ModuleNotFoundError :	Import operation fails
ex;- import mathh # math - spelling mistake that's why exception raised.
Error: ModuleNotFoundError: No module named 'mathh'



'''

