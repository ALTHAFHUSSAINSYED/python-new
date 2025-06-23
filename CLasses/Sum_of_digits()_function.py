# Write a function sum_of_digits(n) that returns the sum of all digits in a number n.
# Sum_of_Number_digits_logic
'''
sum = 0
num = input("Enter the Number = ")
for i in num:
    sum += int(i)
print(sum)

# Sum_of_Number_digits_logic_2
num = int(input("Enter the Number = "))
sum = 0
while num > 0:
    r = num % 10
    sum += r
    num = num // 10
print(sum)
'''
#without user_input_list
def Sum_of_digit(*numbers):
    for num in numbers:
        result = sum(numbers)
    return f"Sum of the digits of a {numbers} is = {result}"
print(Sum_of_digit(2,3,7))



#without user_input
def Sum_of_digits(Num):
    initial_num =Num
    Sum = 0
    while Num > 0 :
        r = Num % 10
        Sum += r
        Num = Num // 10
    return f"Sum of the digits of the Number {initial_num} is = {Sum}"
print(Sum_of_digits(2391))

#with user_input
def sum_of_digits(num):
    sum =0
    for i in num:
        sum += int(i)
    return f"Sum of digits of a Number {num} is = {sum}"
print(sum_of_digits(input("Enter the Number = ")))

