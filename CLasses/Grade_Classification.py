'''
3.Grade Classification Explanation:
The code classifies a student's grade based on their score using conditional statements:

Marks = int(input("Enter the Marks = "))

match Marks :
    case _ if 90 <= Marks <= 100 :
        print("A GRADE")
    case _ if 80 <= Marks < 90 :
        print("B GRADE")
    case _ if 70 <= Marks < 80 :
        print("C GRADE")
    case _ if 60 <= Marks < 70 :
        print("D GRADE")
    case _ :
        print("F GRADE")
'''

marks = int(input("Enter the Marks = "))
if 90 <= marks <= 100 :
    print("A ~ GRADE")
elif 80 <= marks < 90 :
    print("B ~ GRADE")
elif 70 <= marks < 80:
    print("C ~ GRADE")
elif 60 <= marks < 70 :
    print("D ~ GRADE ")
else :
    print("F ~ GRADE ")