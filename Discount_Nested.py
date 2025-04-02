# Calculate the discount on different price ranges based on nested if condition.
amount = int(input("Enter the Amount = "))
if amount <= 1000 :
    discount = amount * 10/100
elif 1000 <= amount <= 5000 :
    discount = amount * 20/100
elif 5000 <= amount <= 10000 :
    discount = amount * 30/100
else :
    discount = amount * 50/100
discount_amount = amount - discount
print ("Pay Amount Of Rs",discount_amount)