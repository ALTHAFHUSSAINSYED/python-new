'''
CONCEPT: Multiple Function Demonstrations
==========================================
ANALOGY: This file is like a function sampler platter - different functions demonstrating
various concepts: conditional logic, *args, **kwargs, and random selection.

Three functions showcased:
1. corona() - Vaccine efficiency checker
2. order_food() - Food ordering with *args
3. time_spent() - Time tracking with *args and **kwargs
'''

import random  # Import random module for random number generation

# FUNCTION 1: Vaccine efficiency checker
def corona(vaccine,efficiency):  # Function to evaluate vaccine based on efficiency percentage
    if 50 <= efficiency <= 75:  # Moderate efficiency (50-75%)
        print(f"This {vaccine} is not bad to use,coz it has {efficiency}% efficiency")
    elif 75 <= efficiency <= 100:  # High efficiency (75-100%)
        print(f"This {vaccine} is good to use,coz it has {efficiency}% efficiency")
    else:  # Low efficiency (below 50%)
        print(f"This {vaccine} is bad to use, coz it has {efficiency}% efficiency ")


# FUNCTION 2: Food ordering with variable arguments
def order_food(min_order,*args):  # min_order is required, *args is optional additional items
    print(f"you ordered the food : {min_order}")  # Print main order
    
    for x in args:  # Loop through additional items (*args collects them as tuple)
        print(f"you ordered the food : {x}")  # Print each additional item
    # Example: order_food("Pizza", "Coke", "Fries") 
    # Output: you ordered the food : Pizza
    #         you ordered the food : Coke
    #         you ordered the food : Fries


# FUNCTION 3: Time tracking with random selection
def time_spent(*args,**kwargs):  # *args for numbers, **kwargs for activities
    # *args collects positional arguments as tuple
    # **kwargs collects keyword arguments as dictionary
    
    args = sum(args)+random.randint(0,30)  # Sum all time values + random 0-30 minutes
    # Example: time_spent(10, 20, 30, ...) → sum=60, plus random 15 → 75
    
    choice = random.choice(list(kwargs.keys()))  # Randomly pick one activity key
    # kwargs.keys() → dict_keys(['hobby', 'work', 'study'])
    # list(...) → ['hobby', 'work', 'study']
    # random.choice(...) → randomly picks one: e.g., 'work'
    
    print(f"I have spent {args} minutes of time for {kwargs[choice]}")
    # If choice='work' and kwargs={'work': 'DevOps', ...}
    # Output: "I have spent 75 minutes of time for DevOps"

# Example usage (commented):
# corona("Pfizer", 85)  # Output: "This Pfizer is good to use,coz it has 85% efficiency"
# order_food("Burger", "Fries", "Shake")  # Orders burger + sides
# time_spent(20, 30, 40, hobby="Reading", work="Coding", study="Python")  # Random activity

