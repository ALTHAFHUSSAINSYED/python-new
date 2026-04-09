'''
6. Discount Based on Loyalty Points
====================================
CONCEPT: Tiered Discount System
ANALOGY: Think of this like a video game reward system:
- Bronze Level (50-99 points): Small reward - 5% discount
- Silver Level (100-199 points): Medium reward - 10% discount
- Gold Level (200+ points): Big reward - 20% discount
- No Level (<50 points): No reward yet - keep playing!

This code offers a discount based on the user's loyalty points:

Input: User's loyalty points (e.g., 150)
Output: Discount percentage
- points >= 200 → "Discount: 20%"
- 100 <= points < 200 → "Discount: 10%"
- 50 <= points < 100 → "Discount: 5%"
- points < 50 → "No Discount"

Approach: Check loyalty points in descending order (highest to lowest) to determine
appropriate discount. Higher points = better discount!

ALTERNATIVE APPROACH (commented) - Using match-case (Python 3.10+):
Loyalty_Points = int(input("Enter the Loyalty Points = "))
match Loyalty_Points:
    case _ if Loyalty_Points >= 200:
        print("Discount: 20%")
    case _ if 100 <= Loyalty_Points < 200:
        print("Discount: 10%")
    case _ if 50 <= Loyalty_Points < 100:
        print("Discount: 5%")
    case _:
        print("No Discount")
'''

Points = int(input("Enter the Number = "))  # Take loyalty points input and convert to integer

if Points >= 200:  # Check if points are 200 or more (Gold tier)
    print("Discount: 20%")  # Highest discount for most loyal customers
elif Points >= 100 and Points < 200:  # Check if points are 100-199 (Silver tier)
    print("Discount: 10%")  # Medium discount for regular customers
elif Points >= 50 and Points < 100:  # Check if points are 50-99 (Bronze tier)
    print("Discount: 5%")  # Small discount for new customers
else:  # All other cases (points < 50)
    print("No Discount")  # Not enough points for discount yet
