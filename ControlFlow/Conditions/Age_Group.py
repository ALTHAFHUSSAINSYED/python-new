'''
5. User Age Group Classifier
=============================
CONCEPT: Age Group Categorization using Range Conditions
ANALOGY: Think of life stages like school grades:
- Child: Elementary school (0-12)
- Teenager: Middle & High school (13-19)
- Adult: College & Career building (20-39)
- Middle-aged: Established career (40-59)
- Senior: Retirement age (60+)

This code categorizes a user based on their age into different groups:

Input: The user's age (e.g., 25)
Process:
- If age < 13 → "Child"
- If 13 <= age < 20 → "Teenager"
- If 20 <= age < 40 → "Adult"
- If 40 <= age < 60 → "Middle-aged"
- If age >= 60 → "Senior"

Approach: Age is checked against various ranges using if-elif-else chain

ALTERNATIVE APPROACH (commented) - Using match-case (Python 3.10+):
Age = int(input("Enter the AGE = "))
match Age:
    case _ if Age < 13:
        print("Child")
    case _ if Age >= 13 and Age < 20:
        print("Teenager")
    case _ if Age >= 20 and Age < 40:
        print("Adult")
    case _ if Age >= 40 and Age < 60:
        print("Middle-aged")
    case _:
        print("Senior")
'''

age = int(input("Enter the Age = "))  # Take user input and convert to integer

if age < 13:  # Check if age is less than 13
    print("Child")  # Ages 0-12: Child category
elif 13 <= age < 40:  # Check if age is between 13 and 39
    print("Adult")  # Ages 13-39: Adult category (NOTE: Skips "Teenager" - see corrected version below)
elif age >= 40 and age < 60:  # Check if age is between 40 and 59
    print("Middle-aged")  # Ages 40-59: Middle-aged category
else:  # All other cases (age >= 60)
    print("Senior")  # Ages 60+: Senior category

# NOTE: Current code has a logic issue - it combines Teenager and Adult into one category (13-39).
# Corrected version should be:
# elif 13 <= age < 20:
#     print("Teenager")
# elif 20 <= age < 40:
#     print("Adult")