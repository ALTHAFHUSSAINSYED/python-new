#restarent menu

item1 = "HotDog $30"
item2 = "Donut $40"
item3 = "Burger $35"
item4 = "Pizza $65"

print("Menu Card")
if len(item1) <= 11 :
    print(item1.replace(" ","-"*10))
if len(item2) <= 9:
    print(item2.replace(" ","-"*11))
if len(item3) <= 10 :
    print(item3.replace(" ","-"*10))
if len(item4) <= 9:
    print(item4.replace(" ","-"*11))

#method 2

item1 = "Hot Dog"
item1_price = "$30"
item2 = "Donut"
item2_price = "$40"
item3 = "Burger"
item3_price = "$35"
item4 = "Pizza"
item4_price = "$65"
print("Menu card")
dash = 20-(len(item1)+len(item1_price))
print(item1+"-"*dash+item1_price)
dash = 20-(len(item2)+len(item2_price))
print(item2+"-"*dash+item2_price)
dash = 20-(len(item3)+len(item3_price))
print(item3+"-"*dash+item3_price)
dash = 20-(len(item4)+len(item4_price))
print(item4+"-"*dash+item4_price)

#method 3

Menu = [("Hot Dog","$30"),
        ("Donut","$40"),
        ("Burger","$35"),
        ("Pizza","$65")]
line_length = 20
print("Menu Card ")
for item,price in Menu:
    dash = line_length - len(item) -len(price)
    print(item+"-"*dash+price)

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