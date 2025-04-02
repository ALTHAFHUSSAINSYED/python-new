# counting the number of digits of a given number
n = int(input("Enter the number = "))
count = 1
while n>=0 :
    r = n % 10
    d = n // r
    print(count,d)
    count = count +1
