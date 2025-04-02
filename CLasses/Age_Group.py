'''
5.User Age Group :
This code categorizes a user based on their age into different groups:
Input: The user's age (e.g., 25).
Process:
If the age is less than 13, it prints "Child".
If the age is between 13 and 19 (i.e., less than 20), it prints "Teenager".
If the age is between 20 and 39 (i.e., less than 40), it prints "Adult".
If the age is between 40 and 59 (i.e., less than 60), it prints "Middle-aged".
If the age is 60 or older, it prints "Senior".
Approach: The age is checked against various ranges, and based on where the user's age falls, they are assigned to a specific age group.

Age = int(input("Enter the AGE = "))
match Age :
    case _ if Age < 13 :
        print("Child")
    case _ if Age >= 13 and Age< 20 :
        print("Teenager")
    case _ if Age >= 20 and Age < 40 :
        print("Adult")
    case _ if Age >= 40 and Age < 60 :
        print("Middle-aged")
    case _ :
        print("Senior")
'''

age = int(input("Enter the Age = "))
if age < 13 :
    print("Child")
elif 13 <= age < 40 :
    print("Adult")
elif age >= 40 and age < 60 :
    print("Middle-aged")
else :
    print("Senior")