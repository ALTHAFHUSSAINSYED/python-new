"""
CONCEPT: Comprehensive Exception Handling - Safe Division Program
Demonstrates robust error handling using try-except-else-finally blocks.
Think of building bulletproof code that gracefully handles all possible errors.

ANALOGY: Like a safety net system with multiple layers - catch different types of
errors at each layer, provide helpful feedback, and always clean up properly (finally).

EXCEPTION TYPES HANDLED:
- ZeroDivisionError: Dividing by zero (math error)
- ValueError: Non-numeric input (conversion error)
- NameError: Undefined variable (rare in this code)
- Exception: Catch-all for any other errors

FLOW: Loop until successful division → try input → catch errors → retry OR success → cleanup
"""

'''
Question 5:
Write a Python program that asks the user to divide two numbers.
Handle the following exceptions:
Division by zero
Invalid input (non-numeric)
Use try, except, and finally blocks appropriately.
'''

import math  # Import math module (not used in this program, leftover import)
result = None  # Initialize result variable to None (used to track if division succeeded)
while True:  # Start infinite loop - will run until break is called (successful division)
    try:  # Try block - code that might raise exceptions
        user_input1 = int(input("Enter the Number only = "))  # Get first number from user and convert to integer
        user_input2 = int(input("Enter the Number only = "))  # Get second number from user and convert to integer
        result = user_input1 / user_input2  # Perform division (might raise ZeroDivisionError)
    except ZeroDivisionError:  # Catch division by zero error (e.g., 10/0)
        print("Any number divisible by zero is error only")  # Print error message
        continue  # Skip rest of loop and start next iteration (ask for input again)
    except ValueError:  # Catch invalid input error (when user enters non-numeric value like "abc")
        print("Non-numeric values are not allowed for division")  # Print error message
        continue  # Skip rest of loop and start next iteration
    except NameError:  # Catch undefined variable error (unlikely in this program - defensive coding)
        print("unreferenced values raises NameError")  # Print error message
        continue  # Skip rest of loop and start next iteration
    except Exception as e:  # Catch any other exception not handled above (catch-all)
        print("if all other errors identified then e Exception will be raised")  # Print generic error message
        continue  # Skip rest of loop and start next iteration
    else:  # Runs only if no exception occurred in try block (successful division)
        print(f"Division of two numbers {user_input1}/{user_input2} = {result} ")  # Print successful result
        break  # Exit the loop (stops the while True loop)
    finally:  # Always runs, whether exception occurred or not (cleanup/logging block)
        if result is None:  # Check if division failed (result is still None)
            print("Error occurred try again.!")  # Print retry message
        else:  # Division succeeded (result has a value)
            print(f"Got a result : {result},Hence Program ended.!")  # Print success message




















