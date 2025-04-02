# Counting Sum of the numbers
number = int(input("Enter the Number = "))
sum = 0

while number > 0 :
      r = number % 10
      number = number // 10
      sum = sum + 1
      print('Sum of Digits is', sum)

