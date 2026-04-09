'''
🔄 CONCEPT: Generators & Decorators in Python
===============================================
ANALOGY: Generators are like a PIZZA OVEN that makes ONE SLICE AT A TIME.
Instead of baking 100 pizzas at once (memory-intensive), you make slices
when customers order them. This saves space and is memory-efficient!

REAL-WORLD COMPARISON:
- Regular Function → Buffet (all food prepared upfront)
- Generator Function → Made-to-Order Restaurant (prepare as needed)
- yield → Serve one dish, pause, wait for next order
- yield from → Delegate to another chef (sub-generator)

GENERATORS: Functions that yield values ONE AT A TIME using yield keyword
DECORATORS: Functions that WRAP other functions to add extra functionality

BUILT-IN GENERATORS: range(), enumerate(), map(), filter()
'''

# Generators & Decorators.


#Generators : A generator is a function that yields values one at a time using the yield
# keyword instead of returning them all at once. It helps save memory and is useful when
# dealing with large datasets or streams.
#generators have 2 keywords yield and yield from()

# yield -> The yield keyword is used inside a function to make it a generator.
         # It pauses the function and returns a value to the caller.
         # When the generator is called again, it resumes from where it left off.
         # It’s memory-efficient, especially when working with large sequences.

#yield from() -> The yield from keyword is used to delegate part of a generator’s operation to
              # another generator or iterable.
              #It yields all values from the sub-generator or iterable.
              #t's a shortcut for writing a loop like:
              #for item in iterable: yield item
              #yield from() must be inside the function.
'''

Generator Type|:               Usage Example
Generator Function|:           yield inside a function
Generator Expression|:         (x*x for x in range(5))
Built-in Generator Functions|: range(), enumerate(), map()

enumerate() : ->        Generates index + value.
range() : -> 	        Generates numbers.
map(), filter() : ->	Lazily apply functions.They are lazy — they generate values only
                        when needed

range EX:-
for i in range(3):
    print(i)
#output :- 0
           1
           2

enumerate EX:-
for idx, char in enumerate("abc"):
    print(idx, char)
#output :- 0 a
           1 b
           2 c
'''
#EX: -
def square_numbers(limit): # limit =5
    num = 1
    while num < limit:
        yield num**2
        num += 1
user_input = 5
def get_squares():
    yield from square_numbers(user_input)

for i in get_squares():
    print(i)


'''
#When to use yield and return with daily-life examples?
1. Meal Courses in a Restaurant example? for yield example
we order 1st starters then main course then end with a desert.
'''
def restaurant_menu_order():
    yield "starters"
    yield "main-course"
    yield "desert"
print(restaurant_menu_order())
print(",".join(restaurant_menu_order()))


'''
2.Buffet meal in function example for return function?
-> In Buffet we will keep all the starters,main course,desert in the plate at a time
where as there will be no space left in plate.
'''
def buffet_meal(plate):
    return plate
user_input = ["starters","main course","deserts"]
print(buffet_meal(user_input))

'''
✅ yield vs return in Python

Feature |            yield (Generator)                           
Type |               Generator function                       
Returns |            A generator object (lazy sequence) 
Usage Style|         Used with iteration (for loop or next()) 
Memory Efficiency |  ✅ High – values produced one at a time          
Can be infinite? |   ✅ Yes – ideal for infinite sequences or streaming data 
Use Case |           Large files, streams, infinite data, pipelines 
Pauses Execution? |  ✅ Yes – pauses at each yield and resumes on next call 
Example Use Case |   Reading big logs, streaming API data, large calculations 
Example Output |     generator object 
Access Method |      for x in generator: or next(generator) 


Feature |            return
Type |               Regular function
Returns |            A single value or full result
Usage Style |        Used when you need the whole result at once
Memory Efficiency |  ❌ Low – entire result stored in memory
Can be infinite? |   ❌ No – function must end with one return
Use Case  |          Small results, summaries, direct calculations
Pauses Execution? |  ❌ No – exits immediately after returning
Example Use Case |   Calculating a total price, getting a full list from DB
Example Output |     Actual data (e.g., list, string, int)
Access Method |      Just use the returned value

'''
#decarator : A decorator is a function that takes another function as input, adds some
# behavior to it, and then returns a new function.
# A decorator is a function that modifies the behavior of another function
# without changing its code. It’s often used to add functionality like logging, timing,
# or access control.
# 1. inner function is must ex :- def wrapper() -> wrapper is just a name. not a built-in function.
# 1. '@' symbol (Decorator syntax)
# Used to apply a decorator to a function.

#EX: -
def my_decorator(func_as_input):  # func_as_input is the function being decorated
    def cover():  # This inner function will wrap around the original
        print("Hello, I'M the Inner function")
        func_as_input()  # Call the original function:def my_decorated(func_as_input) =def my_decorated(print_fun)
        print("Program ended..!")
    return cover  # ✅ Return the function itself, not the result

@my_decorator  # This applies the decorator to print_fun
def print_fun():  # This is the original function passed to the decorator
    print("Hello, I'M the function passed as a parameter in main function.")

print_fun()  # ✅ This now runs the decorated version of print_fun

#EX :-
#print_fun -> passes the functions -> without '()' parenthesis.
#print_fun() -> returns the function immediately-> with '()' parenthesis.

#why we use decorator?Explain with daily life examples?
#Decorators are used to add extra functionality to a function or method —
# without changing its actual code.
'''
Main reasons to use decorators:

Purpose              	  Explanation
Code Reusability        : You can write common code (like logging, timing, security checks) 
                          once and apply it everywhere.
Separation of Concerns	: Keeps the main function focused on its real job — other features 
                          are handled separately.
Clean and Readable Code	: Instead of modifying original functions, you "decorate" them 
                          clearly with @decorator_name.
Extensibility	        : You can easily add, remove, or change behaviors without touching 
                          the original function.
                          
Real-life examples where decorators are useful:

* Authentication check before accessing a page (web development).
* Logging every time a function runs.
* Measuring execution time of a function (for performance tuning).
* Access control: only admin users can run some functions.
* Retry logic: automatically retry if a function fails.

'''

# without decorator example :
def greet():
    print("Hello!")
# You manually add features everywhere (not clean)
print("Before greet")
greet() # called the greet() function.so it prints Hello!
print("After greet")


# with decorator example :

def greet1(func):
    def wrap():
        print("Before greet")
        func()
        print("After greet")
    return wrap
@greet1 # with this decorator call_func = wrap,where as inside wrap -> func() = call func.
        # so, it return first -> Before greet -> Hello!(func () = call_func()) -> After greet
def call_func(): #-> it means def greet1(def call_func) where call_func = func
    print("Hello!")
call_func()
'''
flow diagram:
call_func -> greet1(call_func) -> returns wrap -> call_func = wrap -> call_func() calls wrap()

✅ Tiny Visualization:

At start:
call_func --> original function

After decorating:
call_func --> wrap function # because def wrap() is the inner function of def greet1(func)

Inside wrap, you still call the original function by doing:
func()  # where func = original call_func

Daily-life examples of decorators :

1.Wearing a jacket over your shirt
Original you = wearing a plain shirt (normal function)
Decorator = putting on a jacket (extra functionality)
Now you’re still you, but you have extra style because of the jacket!
✅ Idea: You didn’t change the shirt (function), but added something.

2.Gift wrapping a present
Original thing = a gift
Decorator = the gift wrap
When you give it to someone, it looks better and feels special.
✅ Idea: The core gift stays the same, but you wrapped it nicely.

3.Adding toppings to a pizza
Plain pizza = base function
Decorator = adding cheese, mushrooms, olives
You still eat the pizza 🍕, but with extra flavor.
✅ Idea: Adding features dynamically.

🔥Types of Decorators in Python
Mainly there are four important types:

Type	                Meaning	                        Example Use
Function Decorators|	Decorate a normal function|	    Logging, timing, authentication
Class Decorators|	    Decorate a class|	            Modifying behavior of classes
Built-in Decorators|	Provided by Python itself|      Used inside classes
	                    (like @staticmethod) 
Decorator with|         Decorators that accept |	    Retry attempts, access control
Arguments               parameters themselves

DecoratorType               Purpose
Function Decorator :        Add behavior to functions
Class Decorator :           Add or modify class behavior
Built-in Decorators :       Used in class methods (@staticmethod, etc)
Decorator with Arguments :  Flexible decorators with parameters

'''
#✅ 2. Class Decorator ex :

def class_decorator(cls):
    class NewClass(cls):
        def new_method(self):
            return "New method added!"
    return NewClass

@class_decorator
class MyClass:
    def old_method(self):
        return "Old method."

obj = MyClass()
print(obj.old_method())
print(obj.new_method())

#output : -
# Old method.
# New method added!

#✅ 3.Built-in Decorators ex:
#Decorator |:     What it does
#@staticmethod |: Method does not access self
#@classmethod |:  Method gets cls (class itself)
#@property |:     Makes method behave like an attribute

class Example:
    @staticmethod
    def greet():
        print("Hello from static method!")

Example.greet()

#sql :
#output : -
#Hello from static method!

#✅ 4.Decorators with Arguments :
#Decorators that accept their own parameters! :
def repeat(times):
    def decorator(func):
        def wrapper():
            for _ in range(times):
                func()
        return wrapper
    return decorator

@repeat(3)  # repeat greet 3 times
def greet():
    print("Hi!")

greet()

#output :-
#Hi!
#Hi!
#Hi!




