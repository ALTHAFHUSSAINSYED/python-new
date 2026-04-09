'''
CONCEPT: Using *args and **kwargs Together with Random Module
==============================================================
ANALOGY: Think of *args as collecting loose change (numbers) and **kwargs as collecting
labeled items (hobby="Dance", work="DevOps"). This function randomly picks one label
and adds up all the numbers!

random module provides random number generation and random selection.
'''

import random  # Import random module for random operations

def time_spent(*args,**kwargs):  # Accepts variable positional and keyword arguments
    # *args collects positional arguments as tuple: (10, 20, 10)
    # **kwargs collects keyword arguments as dict: {"hobby": "Dance", "work": "DevOps", ...}
    
    args=sum(args)+ random.randint(0,60)  # Sum all args and add random 0-60 minutes
    # sum((10, 20, 10)) = 40, then add random number like 35 → 75
    
    choice= random.choice(list(kwargs.keys()))  # Randomly pick one key from kwargs
    # kwargs.keys() → dict_keys(['hobby', 'work', 'watch'])
    # list(...) → ['hobby', 'work', 'watch']
    # random.choice(...) → randomly picks one: e.g., 'work'
    
    print(f"I have spent {args} minutes time for {kwargs[choice]}")
    # If choice='work', kwargs['work']='DevOps'
    # Output: "I have spent 75 minutes time for DevOps"

time_spent(10,20,10,hobby="Dance",work="DevOps",watch="movie")
# 10, 20, 10 → *args (positional)
# hobby="Dance", work="DevOps", watch="movie" → **kwargs (keyword)
# Random output example: "I have spent 75 minutes time for movie"
