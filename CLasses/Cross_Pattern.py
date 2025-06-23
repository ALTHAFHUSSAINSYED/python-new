'''
num =4
count = 2
for i in range(1,num+1):
    if i == 3 or i == 4 :
        print( "* " +"  " * (i -2 ) + "* " )
    else :
        space = "  " * 2 * (num - i)
        print(i * "* " + space )
for i in range(num):
    if i == 0 or i == 1 :
        print( "* " + "  " *  count +  "* ")
        count -= 1
    else :
        spaces = "  " * 2 * i
        print((num-i) * "* " + spaces )

'''

num = 4
# For num=4, the total width of each line is fixed at 2*num + 3 = 11 characters.
total_width = 2 * num + 3  # total_width = 11

# Upper half of the pattern
for i in range(num):
    if i == 0:
        left = "*"
    else:
        left = "*" + " " * i + "*"
    # Calculate the gap width so that the entire line becomes total_width characters.
    gap = " " * (total_width - 2 * len(left))
    print(left + gap + left)

# Lower half: mirror of the upper half
for i in range(num-1, -1,-1):
    if i == 0:
        left = "*"
    else:
        left = "*" + " " * i + "*"
    gap = " " * (total_width - 2 * len(left))
    print(left + gap + left)

