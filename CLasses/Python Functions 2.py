'''
Types of Functions in Python :
 * Built-in Functions : - These are the in-built functions of python ex:- len(),min()
 * User_defined Functions :- These are the functions created by users with (def) function
                             keyword.
 *Lambda Function :- A lambda function is a small anonymous function in Python — it’s used
  when you need a quick, short function for a small task, without
  formally defining it with def.
  think of it as a one-line mini function — useful when you don’t want to name
  the function because you’ll use it just once (e.g., inside map(), sorted(), etc.).
  lambda arguments: expression -> lambda x,y : x+y
  add = lambda x, y: x + y
  print(add(3, 5))  # Output: 8

*Recursive Function :- A recursive function is a function that calls itself to solve
                       smaller parts of a problem.
 A recursive function is a function that calls itself within its
 body and typically has:
 A base case – when to stop recursion.
 It works by breaking a big problem into smaller and smaller sub-problems, until it
 reaches a point where it stops — this is called the base case.
 A recursive case – when the function calls itself.
 ex :-
 def factorial(n):
    if n == 1:
        return 1  # base case
    else:
        return n * factorial(n - 1)  # recursive call

 print(factorial(5))  # Output: 120 (5*4*3*2*1)

*High order Functions : A higher-order function is a function that either:
 Takes another function as an argument
             OR
 Returns a function as its result
 A function is higher-order if it works with functions as data — meaning it can accept
 functions as input or produce functions as output.
 built-in higher order functions :
 Function	    What it does
  map()	 ->     Applies a function to all items in a list
 filter() ->	Filters items based on a condition
 sorted() ->	Sorts using a key function (key=lambda)

 ex : -

#High order function example
def square(n):
    return n**2
numbers = [2,3,4,5]
squared = list(map(square,numbers))# square is a function
print(squared)

#with user_input
def square(num):
    square =list(map(lambda n : n ** 2,num))
    return square
numbers = list(map(int,input("Enter the Numbers = ").split()))
print(square(numbers))

# Filter function example :
def find_even_num(n):
    lambda_func = lambda x : x % 2 == 0
    filter_even = list(filter(lambda_func,n))
    return filter_even
user_input = list(map(int, input("Enter the Number = ").split()))
print(find_even_num(user_input))

#Sorted function descending alphabetical order function example :
def sort_fun(words):
    result = sorted(words,key=len)
    result.sort(reverse=True)
    return result
user_input=list(input("Enter the Words = ").split())
print(sort_fun(user_input))


Function	Order of Arguments (What Comes First?)	Notes
sorted()	sorted(words, key=lambda x: ...)	key= used for sorting criteria
min() / max()	min(numbers, key=lambda x: ...)	key= used for comparison criteria
map()	map(lambda x: ..., words)	No key=, function comes first
filter()	filter(lambda x: ..., words)	No key=, function comes first

'''
#Sorted function descending  order by word length function example :
def sort_fun(words):
    result = sorted(words,key=len,reverse =True)
    return result
user_input=list(input("Enter the Words = ").split())
print(sort_fun(user_input))
