# Given a list of integers, return a new list where each number is multiplied by 10 using map() and lambda.

def multipy_by_10(num):
    multiply = list(map(lambda x : x * 10,num))
    return multiply
number = int(input("Enter the Number = "))
user_input = []
for i in range(1,number+1):
         elements = i
         user_input.append(i)
print(multipy_by_10(user_input))
