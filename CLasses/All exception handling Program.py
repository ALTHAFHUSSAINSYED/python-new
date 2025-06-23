'''
Question 5:
Write a Python program that asks the user to divide two numbers.
Handle the following exceptions:
Division by zero
Invalid input (non-numeric)
Use try, except, and finally blocks appropriately.
'''

import math
result =None
while True:
    try:
        user_input1 = int(input("Enter the Number only = "))
        user_input2 = int(input("Enter the Number only = "))
        result = user_input1 / user_input2
    except ZeroDivisionError:
        print("Any number divisible by zero is error only")
        continue
    except ValueError:
        print("Non-numeric values are not allowed for division")
        continue
    except NameError:
        print("unreferenced values raises NameError")
        continue
    except Exception as e:
        print("if all other errors identified then e Exception will be raised")
        continue
    else:
        print(f"Division of two numbers {user_input1}/{user_input2} = {result} ")
        break
    finally:
        if result is None:
            print("Error occurred try again.!")
        else:
            print(f"Got a result : {result},Hence Program ended.!")




















