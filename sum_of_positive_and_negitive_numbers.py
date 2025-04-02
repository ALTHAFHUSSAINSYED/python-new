# Sum of positive and negative numbers
num_of_nums = int(input("Enter the limit = "))
sum1 = 0
sum2 = 0
count = 0
while count < num_of_nums :
    n1 = int(input("Enter the positive numbers = "))
    n2 = int(input("Enter the Negative numbers = "))
    sum1 = sum1 + n1
    sum2 = sum2 + n2
    count = count + 1

print("Sum of Positive numbers are =",sum1)
print("Sum of the Negative numbers are =",sum2)
print("Sum of Positive and Negative numbers are = ",sum1,sum2,"=",sum1+sum2)
