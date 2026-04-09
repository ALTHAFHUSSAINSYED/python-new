'''
CONCEPT: Tiered Discount Calculator
====================================
ANALOGY: Think of this like shopping tiers at a store - the more you spend, the bigger
your discount! It's like loyalty rewards:
- Small purchase (≤1000): 10% discount (Bronze tier)
- Medium purchase (1001-5000): 20% discount (Silver tier)
- Large purchase (5001-10000): 30% discount (Gold tier)
- Mega purchase (>10000): 50% discount (Platinum tier)

This program calculates discount based on purchase amount using nested if-elif conditions.
Higher spending = better discount percentage!
'''

# Calculate the discount on different price ranges based on nested if condition
amount = int(input("Enter the Amount = "))  # Take purchase amount input and convert to integer

if amount <= 1000:  # Check if amount is 1000 or less
    discount = amount * 10 / 100  # Calculate 10% discount (multiply by 10/100)
elif 1000 <= amount <= 5000:  # Check if amount is between 1001-5000
    discount = amount * 20 / 100  # Calculate 20% discount
elif 5000 <= amount <= 10000:  # Check if amount is between 5001-10000
    discount = amount * 30 / 100  # Calculate 30% discount
else:  # If amount > 10000
    discount = amount * 50 / 100  # Calculate 50% discount (best deal!)

discount_amount = amount - discount  # Calculate final amount after subtracting discount
print("Pay Amount Of Rs", discount_amount)  # Display final payable amount

# Example: If amount = 3000
# → Falls in 1000-5000 range
# → discount = 3000 * 20/100 = 600
# → discount_amount = 3000 - 600 = 2400
# → Output: "Pay Amount Of Rs 2400"