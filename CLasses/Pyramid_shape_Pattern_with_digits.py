
num = 5
for i in range(1,num+1):
    spaces = " " * (num - i)
    print(spaces + (str(i) + " ") * (2 * i - 1) + spaces)

''''
num = 5
for i in range(1, num + 1):
    spaces = " " * (num - i)  # Leading spaces
    numbers = (str(i) + " ") * (2 * i - 1)  # Correct formula for pyramid
    print(spaces + numbers.strip())  # Print correctly aligned pyramid
'''