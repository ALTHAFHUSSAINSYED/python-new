'''
CONCEPT: Weekday Finder using elif Chain
=========================================
ANALOGY: Think of this like a menu at a restaurant - you pick a number (1-7) and 
get the corresponding day. Just like menu item #1 might be "Burger", day #1 is "SUNDAY".

This program maps numbers (1-7) to days of the week using multiple elif conditions.
It's a classic example of using elif chain for multiple exclusive choices.
'''

# Find which day based on the day number using elif conditions
day = int(input("Enter the Day Number = "))  # Take user input (1-7) and convert to integer

if day == 1:  # Check if day is 1
    print("SUNDAY")  # First day of the week
elif day == 2:  # Check if day is 2
    print("MONDAY")  # Second day
elif day == 3:  # Check if day is 3
    print("TUESDAY")  # Third day
elif day == 4:  # Check if day is 4
    print("WEDNESDAY")  # Fourth day
elif day == 5:  # Check if day is 5
    print("THURSDAY")  # Fifth day
elif day == 6:  # Check if day is 6
    print("FRIDAY")  # Sixth day
elif day == 7:  # Check if day is 7
    print("SATURDAY")  # Seventh day
else:  # If day is not 1-7 (invalid input like 0, 8, 100, etc.)
    print("INVALID DAY")  # Error message for invalid input