"""
CONCEPT: Local vs Global Variables - Scope and Lifetime
Explains the difference between variables declared inside vs outside functions.
Think of understanding variable visibility and accessibility in different code regions.

ANALOGY: Global variables are like public announcements everyone can hear. Local variables
are like private conversations inside a room - only people in that room can hear them.

KEY CONCEPTS:
- Global: Declared outside functions, accessible everywhere
- Local: Declared inside functions/loops, only accessible within that scope
- global keyword: Allows function to modify global variable (override local scope)
"""

# Local Variables and Global Variables

'''

# Global Variables -> The variable which declares outside the function is known as
  Global Variable.we can use Global Variable anywhere in the code.
  eg :- Global Variable :
         x = 20  # Global variable (outside function)
        def global_variable():
             print("inner_variable:",x)  # Function can READ global variable
        global_variable()
        print("Global variable:",x)
        # output :- inner variable: 20
                    Global variable: 20



# Local Variables -> The variable which declared inside a function and inside a loop of the
  function is known as Local Variables.

  * it cannot be accessed outside the function.  # Local variables die when function ends
  * if we want to change value of the (local)variable declared inside the function
    then we need to use "global" keyword before local variable declaration to change
    the local variable value to global variable value  # global x allows modification
  * This local variable created when function creates.
  * if function ends then the local variable will dead.  # Local variables have limited lifetime
    eg : - Local variable
           def local_variable():
                x = 10  # Local variable (inside function)
                print(x)
           local_variable()
           # output : - 10
    eg:- Local variable of loop :-  # Loops share scope with their containing function
         def local_variable():
              x = 10  # Local to function
           for i in range(0,1):  # Loop inside function
                 print(x)  # Can access function's local variable
        local_variable()
        # output : - 10
    eg:- Local Variable value changing with global variable value via global keyword.
         x = 20  # Global variable
         def local_variable():
              global x  # Declare intent to modify global variable (must be BEFORE assignment!)
              x = 10  # Now modifies GLOBAL x, not create local x
            for i in range(0, 1):
                print(x)  # Prints 10 (modified global)
         local_variable()
         # After function, global x is now 10 (changed from 20)
'''





