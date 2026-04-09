"""
CONCEPT: Restaurant Menu Formatter (Multiple Approaches)
Demonstrates 4 different ways to format a restaurant menu with aligned prices.
Think of creating a professional-looking menu with items and prices neatly aligned.

ANALOGY: Like typesetting a menu - item names on left, prices on right, dashes filling
the space between to create visual alignment (common in printed restaurant menus).

EXAMPLE OUTPUT:
Menu Card
Hot Dog----------$30
Donut-----------$40
Burger----------$35
Pizza-----------$65
"""

#restarent menu

# METHOD 1: Hardcoded dash counts (inflexible, hard to maintain)
item1 = "HotDog $30"  # Item with price in single string
item2 = "Donut $40"
item3 = "Burger $35"
item4 = "Pizza $65"

print("Menu Card")
if len(item1) <= 11 :  # Check length to determine dash count
    print(item1.replace(" ","-"*10))  # Replace space with 10 dashes
if len(item2) <= 9:  # Different dash count for different lengths
    print(item2.replace(" ","-"*11))  # Replace space with 11 dashes
if len(item3) <= 10 :
    print(item3.replace(" ","-"*10))
if len(item4) <= 9:
    print(item4.replace(" ","-"*11))

#method 2 - Calculated dash count (better, but repetitive)

item1 = "Hot Dog"  # Separate item name
item1_price = "$30"  # Separate price
item2 = "Donut"
item2_price = "$40"
item3 = "Burger"
item3_price = "$35"
item4 = "Pizza"
item4_price = "$65"
print("Menu card")
dash = 20-(len(item1)+len(item1_price))  # Calculate dashes needed to reach width 20
print(item1+"-"*dash+item1_price)  # Print item + dashes + price
dash = 20-(len(item2)+len(item2_price))  # Recalculate for each item
print(item2+"-"*dash+item2_price)
dash = 20-(len(item3)+len(item3_price))
print(item3+"-"*dash+item3_price)
dash = 20-(len(item4)+len(item4_price))
print(item4+"-"*dash+item4_price)

#method 3 - Using list of tuples with loop (BEST - clean and scalable!)

Menu = [("Hot Dog","$30"),  # List of (item, price) tuples
        ("Donut","$40"),
        ("Burger","$35"),
        ("Pizza","$65")]
line_length = 20  # Define total line width
print("Menu Card ")
for item,price in Menu:  # Loop through menu items
    dash = line_length - len(item) -len(price)  # Calculate dashes dynamically
    print(item+"-"*dash+price)  # Print formatted line

#method 4
print("Menu Card")
Menu_card = {"Hot Dog" : "$30",
             "Donut" : "$40",
             "Burger" : "$35",
             "Pizza":"$65"}
length_of_line = 20
for item,price in Menu_card.items():
    dashes = length_of_line - len(item) - len(price)
    print(str(item+ "-"*dashes + price))