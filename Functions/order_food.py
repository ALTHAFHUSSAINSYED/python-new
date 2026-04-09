'''
CONCEPT: Variable Arguments (*args) in Functions
=================================================
ANALOGY: Think of ordering food at a restaurant - you need at least one main dish
(required parameter), but you can order additional items (*args catches extras).

*args allows a function to accept ANY number of additional positional arguments,
which are collected into a TUPLE.
'''

def order_food(min_order,*args):  # min_order is required, *args is optional
    # min_order = mandatory first argument
    # *args = variable number of additional arguments (packed as tuple)
    print(f"you hace ordered : {min_order}")  # Print main order
    
    for x in args:  # Loop through additional items
        # args is a tuple containing all extra arguments
        # Example: if called as order_food("Bonda", "Idli", "dosa")
        # Then args = ("Idli", "dosa")
        print(f"you ordered food : {x}")  # Print each additional item

order_food("Bonda","Idli","dosa","vada","somosa")  # Call with 1 required + 4 additional
# min_order = "Bonda"
# args = ("Idli", "dosa", "vada", "somosa")
# Output: 
# you hace ordered : Bonda
# you ordered food : Idli
# you ordered food : dosa
# you ordered food : vada
# you ordered food : somosa

