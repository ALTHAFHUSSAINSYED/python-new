'''
2.DayName
Multiple Elif Statements
Question: Write a program that checks the day of the week and prints a message according to the day.
Step-by-Step Approach
Understand the Problem: We want the program to:

Day = int(input("Enter the DAY = "))
if Day == 1 :
    print("MONDAY ~ Start of the Work Week")
if Day == 2:
    print("TUESDAY ~ Second day, keep going!")
if Day == 3:
    print("WEDNESDAY ~ Midweek, almost there!")
if Day == 4  :
    print("THURSDAY ~ One more day to Friday!")
if Day == 5 :
    print("FRIDAY ~ It's Friday! Time to relax.")
if Day == 6 :
    print('SATURDAY ~ Enjoy your weekend!')
if Day == 7 :
    print("SUNDAY ~ Rest and recharge for the week ahead.")
'''

day = 3

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day")

# Output: Wednesday
