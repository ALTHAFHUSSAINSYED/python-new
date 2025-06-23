'''

# * Function -> Function is nothing but block of reusable code to perform specific
                action.There are two parts in the function such as :

                 # * Function definition or Function declaration
                 # * Function Call

# * Function definition or Function declaration -> With the help of 'def' keyword we
                 can declare the user defined functions.There are built-in functions
                 in python associated with def().
                 syntax ->
                 def user_defined_function_name(parenthesis to pass parameters) ':' colon
                 eg_1 :- def greet(name) :
                             return "Hello," + name
                         print(greet("Althaf")) -> "Althaf" is an argument here, which is
                output :-                           a parameter's value.
                         Hello,Althaf
# * This user-defined function takes a parameter name and returns a greeting string by
    concatenation "Hello,"with whatever value is passed in. "Hello,"+name = Hello,Althaf
                 eg_2 :- def wishes(): -> Function declaration without parameter
                             print("Hi, How are you?") -> Block of code
                         wishes() -> Calling function to print or execute the code

'''
#eg_1
def greet(name): #Parameter
    return "Hello," + name
print(greet("Althaf")) #Argument, which is value of parameter

#eg_2
def wishes(names = "Guest"): #Parameter
    print("Hi, How are you?")
print(wishes())

'''

# * Types of Arguments :

* Positional Arguments or Parameters -> no.of parameters in function declaration  must be
  equal to no.of arguments in function call and also correct position also must required.
 
'''
#Eg :- Positional Arguments or Parameters :

def wishes(name,age):
    print(f"Hi My Name is {name},I am {age} old")
wishes("Althaf",20) # if we not follow proper position in fucntion call then
                               # output will be :- Hi My name is 20, I am Althaf old
'''
* Keyword Arguments or parameters -> if you are working with keyword arguments no need 
  to follow the order.
'''
#Eg :- Keyword Arguments or parameters :

def wishes(name,age):
    print(f"Hi, My name is {name} and I am {age} old")
wishes(name="Althaf",age=20) # name and age are keywords arguments in function call.

'''
* Default Arguments or parameters -> Default arguments are executed by default
  of which the arguments passed at the time of function declaration i.e; 
  "def wishes(name = "Althaf", age = 20)" whenever you the call the function
  by print(wishes) the default agrument values will be printed :- "Althaf", 20
  if you pass any new arguments or values while calling function i.e;
  " print(wishes("Rajesh", 23))"then the new argument values overwrites the default
  values that are "Althaf", 20.
'''
def wishes(name = "Althaf",age = 20): # default arguments of the parameters
    print(f"Hi, My name is {name} and I am {age} old")
wishes("Rajesh",23) # -> new argument overwrites the default arguments

'''
* Variable length arguments or parameters -> we can insert multiple (individual values)
  arguments by the help of "*" symbol mentioning beside the parameter while declaring 
  the function i.e; " def addition(*numbers): " In this there are two types such as :
  # *Args : it allows passing any no.of positional arguments as a tuple.
     eg_1 :- def addition(*numbers):
                  result = sum(numbers) # we can declare variable in the function as well
                                        #result is a variable and sum() is built-in function
                                        #to add the numbers
                   print("sum :",result)
                addition(23,34,2,8) # 23,34,2,8 are the any no.of positional arguments
                                    # passing with the help of "*" mentioning beside numbers
                                    # parameter at the function declaration.                
'''
#Variable length arguments or parameters (*Args) :
def addition(*numbers):
    result = sum(numbers)
    print("Sum :",result)
addition(23,24,2,8) #output :- Sum : 57

'''
  # **kwargs : it allows passing any no.of keyword arguments as a dictionary
               it is represented by "**" two symbols.
  # dictionary :- In dictionary the data will be represented in the form of
                  key-value pairs. i.e; Name = Althaf, Age =20, Class = 10th.
    eg_2 :- def info(**data):
                for key, value in data.items():
                     print(f"{key} : {value})
             info(Name = "Althaf", Age = 20, School = "Govt School", Location = "NRT")
'''

def info(**kwargs): # **kwargs
    for key, value in kwargs.items():
        print(f"{key} : {value}")
info(Name = "Althaf", Age = 20, School = "Govt School", Location = "NRT") #multiple keywords

#output :
#Name : Althaf
#Age : 20
#School : Govt School
#Location : NRT







