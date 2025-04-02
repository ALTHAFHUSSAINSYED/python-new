'''
6.Discount Based on Loyalty Points:
This code offers a discount based on the user's loyalty points:
Input: The user's loyalty points (e.g., 150).
Process:
If the loyalty points are 200 or more, it prints "Discount: 20%".
If the points are between 100 and 199 (i.e., greater than or equal to 100 but less than 200), it prints "Discount: 10%".
If the points are between 50 and 99 (i.e., greater than or equal to 50 but less than 100), it prints "Discount: 5%".
If the points are less than 50, it prints "No Discount".
Approach: The program checks the loyalty points in descending order to determine the appropriate discount based on the points range, ensuring that higher point values receive a better discount.


Loyalty_Points = int(input("Enter the Loyalty Points = "))
match Loyalty_Points :
    case _ if Loyalty_Points >= 200 :
        print("Discount: 20%")
    case _ if 100 <= Loyalty_Points < 200 :
        print("Discount: 10%")
    case _ if 50 <= Loyalty_Points < 100 :
        print("Discount: 5%")
    case _ :
        print("No Discount")
'''

Points = int(input("Enter the Number = "))

if Points >= 200 :
    print("Discount: 20%")
elif Points >= 100 and Points < 200 :
    print("Discount: 10%")
elif Points >= 50 and Points < 100 :
    print("Discount: 5%")
else :
    print("No Discount")
