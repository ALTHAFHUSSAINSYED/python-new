#Counting Number of digits in a number.
number = int(input("Enter the Number : "))
length=len(str(number))
initial_num = number
count = 0
while count <= length-1 :
      number = number // 10
      count = count+1

print(initial_num,"Total count of digits = ",count)
