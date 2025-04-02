#multiplication of a given number based on while loop condition.

number = int(input("Enter the number = "))
count = 1
while  count<=10 :
    m = number * count
    print(number, "*", count, "=",m)
    count=count+1