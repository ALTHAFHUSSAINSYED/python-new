# Exception Handling in Python :
# Exception handling allows to handle runtime errors without crashing a program.
# In python exception handling we have a total of four blocks:
#-> try
#-> except
#-> else
#-> finally

# syntax :

try :
    # code that raise errors if any
    pass
except :
    # handles the exceptions or errors
    pass
else :
    # no exception occurs.
    pass
finally:
    # always execute the finally block whether the errors or exceptions are reported or not.
    pass

#ex program :

try :
    n = int(input("Enter the Number = "))
    result = 10/n
except ZeroDivisionError: #handle zero divisible error
    print("You can't divisible by Zero")
except ValueError: # Correct type but inappropriate value
    print("Enter only Positive Numbers other than zero")
else :
    print("Result is :",result)
finally :
    print("Program successfully completed")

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

