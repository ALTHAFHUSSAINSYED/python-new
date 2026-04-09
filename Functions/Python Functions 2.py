'''
CONCEPT: Advanced Function Types in Python
===========================================
ANALOGY: Think of functions as tools in a toolbox. This file explores 4 types of tools:
1. Built-in tools (ready to use - like len(), min())
2. Custom tools (you build - def your_function())
3. Lambda tools (quick disposable tools - lambda x: x+1)
4. Higher-order tools (tools that work with other tools - map(), filter())

========================================================================================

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
def square(n):  # Function to square a number
    return n**2  # n raised to power 2
numbers = [2,3,4,5]  # List of numbers to square
squared = list(map(square,numbers))# square is a function passed to map()
# map() applies square() to each element: 2²=4, 3²=9, 4²=16, 5²=25
print(squared)  # Output: [4, 9, 16, 25]

#with user_input
def square(num):  # Function to square all numbers in list
    square =list(map(lambda n : n ** 2,num))  # Lambda for inline squaring
    # lambda n : n ** 2 creates anonymous function for squaring
    # map() applies it to all elements in num
    return square  # Return list of squared numbers
numbers = list(map(int,input("Enter the Numbers = ").split()))  # Get integers
# Example: "2 3 4" → split() → ["2","3","4"] → map(int,...) → [2,3,4]
print(square(numbers))  # Display squared numbers

# Filter function example :
def find_even_num(n):  # Function to filter even numbers
    lambda_func = lambda x : x % 2 == 0  # Lambda to check if even
    # x % 2 == 0 returns True for even, False for odd
    filter_even = list(filter(lambda_func,n))  # Filter keeps only True values
    # filter() tests each element with lambda_func, keeps those returning True
    return filter_even  # Return list of even numbers
user_input = list(map(int, input("Enter the Number = ").split()))  # Get integers
# Example: "1 2 3 4 5" → [1, 2, 3, 4, 5]
print(find_even_num(user_input))  # Output: [2, 4]

#Sorted function descending alphabetical order function example :
def sort_fun(words):  # Function to sort words by length (longest first)
    result = sorted(words,key=len)  # First sort by length (shortest to longest)
    # key=len tells sorted() to compare lengths, not alphabetically
    result.sort(reverse=True)  # Then reverse to get longest first
    # reverse=True flips the order
    return result  # Return sorted list
user_input=list(input("Enter the Words = ").split())  # Get space-separated words
# Example: "apple kiwi banana" → ["apple", "kiwi", "banana"]
print(sort_fun(user_input))


Function	Order of Arguments (What Comes First?)	Notes
sorted()	sorted(words, key=lambda x: ...)	key= used for sorting criteria
min() / max()	min(numbers, key=lambda x: ...)	key= used for comparison criteria
map()	map(lambda x: ..., words)	No key=, function comes first
filter()	filter(lambda x: ..., words)	No key=, function comes first

'''
#Sorted function descending  order by word length function example :
def sort_fun(words):  # Function to sort words by length (longest first)
    result = sorted(words,key=len,reverse =True)  # Sort by length in descending order
    # key=len → sort by character count
    # reverse=True → longest to shortest (descending)
    # Example: ["cat", "elephant", "dog"] → ["elephant", "cat", "dog"] (8, 3, 3 chars)
    return result  # Return sorted list
    
user_input=list(input("Enter the Words = ").split())  # Get space-separated words
# Example: "Python is awesome" → ["Python", "is", "awesome"]
print(sort_fun(user_input))  # Output: ["awesome", "Python", "is"] (7, 6, 2 chars)
