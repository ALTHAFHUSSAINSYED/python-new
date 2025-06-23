# Local Variables and Global Variables

'''

# Global Variables -> The variable which declares outside the function is known as
  Global Variable.we can use Global Variable anywhere in the code.
  eg :- Global Variable :
         x = 20
        def global_variable():
             print("inner_variable:",x)
        global_variable()
        print("Global variable:",x)
        # output :- inner variable: 20
                    Global variable: 20



# Local Variables -> The variable which declared inside a function and inside a loop of the
  function is known as Local Variables.

  * it cannot be accessed outside the function.
  * if we want to change value of the (local)variable declared inside the function
    then we need to use "global" keyword before local variable declaration to change
    the local variable value to global variable value
  * This local variable created when function creates.
  * if function ends then the local variable will dead.
    eg : - Local variable
           def local_variable():
                x = 10
                print(x)
           local_variable()
           # output : - 10
    eg:- Local variable of loop :-
         def local_variable():
              x = 10
           for i in range(0,1):
                 print(x)
        local_variable()
        # output : - 10
    eg:- Local Variable value changing with global variable value via global keyword.
         x = 20
         def local_variable():
              global x #shoulbe be used before local variable declaration.
              x = 10
            for i in range(0, 1):
                print(x)
         local_variable()
'''





