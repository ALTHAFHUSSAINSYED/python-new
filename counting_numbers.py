#Counting Number of digits in a number.
number = int(input("Enter the Number : "))
count = 0
while number > 0 :
      number = number // 10
      count = count+1

print(number,"Total count of digits = ",count)
