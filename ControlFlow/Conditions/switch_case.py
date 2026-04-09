'''
2. DayName - Multiple Condition Checks
=======================================
CONCEPT: Match-Case Statement (Python 3.10+) - Like Switch-Case in other languages
ANALOGY: Think of match-case like a sorting machine in a factory. Each item (day number)
goes down a conveyor belt and falls into the correct bin (day name) based on its value.

This is Python's version of switch-case statement from other languages (C, Java).

Question: Write a program that checks the day of the week and prints a message according to the day.

ALTERNATIVE APPROACH (commented) - Using if-elif chain:
Day = int(input("Enter the DAY = "))
if Day == 1:
    print("MONDAY ~ Start of the Work Week")
if Day == 2:
    print("TUESDAY ~ Second day, keep going!")
if Day == 3:
    print("WEDNESDAY ~ Midweek, almost there!")
if Day == 4:
    print("THURSDAY ~ One more day to Friday!")
if Day == 5:
    print("FRIDAY ~ It's Friday! Time to relax.")
if Day == 6:
    print('SATURDAY ~ Enjoy your weekend!')
if Day == 7:
    print("SUNDAY ~ Rest and recharge for the week ahead.")
'''

day = 3  # Set day to 3 (Wednesday) - can be changed or made dynamic with input()

match day:  # Match statement - compare 'day' value with different cases
    case 1:  # If day equals 1
        print("Monday")  # First day of work week
    case 2:  # If day equals 2
        print("Tuesday")  # Second day
    case 3:  # If day equals 3
        print("Wednesday")  # Midweek - THIS WILL EXECUTE (day=3)
    case 4:  # If day equals 4
        print("Thursday")  # Fourth day
    case 5:  # If day equals 5
        print("Friday")  # Last work day
    case 6:  # If day equals 6
        print("Saturday")  # Weekend day 1
    case 7:  # If day equals 7
        print("Sunday")  # Weekend day 2
    case _:  # Default case (underscore) - catches all other values
        print("Invalid day")  # If day is not 1-7

# Output: Wednesday (because day = 3)
