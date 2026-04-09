'''
3. Grade Classification
=======================
CONCEPT: Grade Classification using Conditional Statements
ANALOGY: Think of grades like levels in a game:
- 90-100: Master level (A grade)
- 80-89: Expert level (B grade)
- 70-79: Intermediate level (C grade)
- 60-69: Beginner level (D grade)
- Below 60: Need more practice (F grade)

This code classifies a student's grade based on their score using if-elif-else statements.

NOTE: The commented code shows an alternative approach using match-case (Python 3.10+):
Marks = int(input("Enter the Marks = "))

match Marks:
    case _ if 90 <= Marks <= 100:
        print("A GRADE")
    case _ if 80 <= Marks < 90:
        print("B GRADE")
    case _ if 70 <= Marks < 80:
        print("C GRADE")
    case _ if 60 <= Marks < 70:
        print("D GRADE")
    case _:
        print("F GRADE")
'''

marks = int(input("Enter the Marks = "))  # Take user input and convert to integer

if 90 <= marks <= 100:  # Check if marks are between 90 and 100 (inclusive)
    print("A ~ GRADE")  # Excellent performance
elif 80 <= marks < 90:  # Check if marks are 80-89 (80 included, 90 excluded)
    print("B ~ GRADE")  # Very good performance
elif 70 <= marks < 80:  # Check if marks are 70-79
    print("C ~ GRADE")  # Good performance
elif 60 <= marks < 70:  # Check if marks are 60-69
    print("D ~ GRADE ")  # Satisfactory performance
else:  # All other cases (marks < 60 or marks > 100)
    print("F ~ GRADE ")  # Fail or invalid marks