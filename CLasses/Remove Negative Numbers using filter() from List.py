# Given a list of integers, use filter() and lambda to remove negative numbers.

def remove_negative_int(num):
    negative_remove =list(filter(lambda x: x > 0,num))
    return negative_remove
user_input = list(map(int,input("Enter the Numbers =").split()))
print(remove_negative_int(user_input))

