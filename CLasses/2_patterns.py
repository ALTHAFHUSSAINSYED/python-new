# combination of 4 patterns
n = int(input("Enter the Number = "))
for i in range(1,n+1):
    space = "  " * 2 * (n-i)
    print(i * "* " + space + i * "* ")
for i in range(n):
    spaces = "  " * 2 * i
    print((n-i) * "* " + spaces + (n-i) * "* ")




