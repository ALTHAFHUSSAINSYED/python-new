num = 4
width = num * 2 + 3
for i in range(num) :
    if i == 0 :
        left = "*"
    else :
        left = "*" + " " * i + "*"
    space = " " * (width - 2 * len(left))
    print(left + space + left)
for i in range(num-1,-1,-1):
    if i == 0 :
        left = "*"
    else :
        left = "*" + " " * i + "*"
    space = " " * (width - 2 * len(left))
    print(left + space + left)