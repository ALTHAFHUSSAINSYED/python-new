#Printing Pattern to form triangle

num = 5
for i in range(1,num+1):
    spaces = " " * (num - i)
    if i == 3 or i == 4 :
        print("* " + " " * (2*(i - 2)) + "*")
    else :
        print( i * "* ")




n = int(input("Enter the Number = "))
print("* ")
for i in range(n-2) :
    spaces = "  " * i
    print("* " + spaces + "* ")
print("* " * n)

num = int(input("Enter the Number = "))
count = num+1
for i in range(num) :
    space = "  " * i
    count -= 1
    print( space + count * "* ")


num2 = 5
for f in range(num2):
    spacing = "  " * f
    stars = "* " * (num2-f)
    print(spacing + stars )

num4 = 5
for m in range(num4) :
    spaced = "  " * m
    star = "* " * (num4-m)
    print(star)
