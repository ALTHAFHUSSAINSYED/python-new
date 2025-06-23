# : Given a list of integers, use filter() and lambda to return only the numbers divisible by 3.

def numbers_divisibe_by_3(nums):
    return list(filter(lambda x : x % 3 == 0,nums))
user_input= int(input("Enter the Range Number = "))
List = range(1,user_input+1)
print(numbers_divisibe_by_3(List))
