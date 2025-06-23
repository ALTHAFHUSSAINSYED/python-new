# Counting Sum of the numbers
number = int(input("Enter the Number = "))
initial_num = number
sum = 0

while number > 0 :
      r = number % 10
      number = number // 10
      sum = sum + 1

print(initial_num,'Sum of Digits is', sum)

