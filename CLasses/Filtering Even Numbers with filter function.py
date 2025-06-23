#  Given a list of integers, use filter() and lambda to return only the even numbers from the list.
def filter_even_num(num):
    lambda_func = lambda x: x % 2 == 0
    even_num = list(filter(lambda_func,num))
    return even_num
user_input = list(map(int,input("Enter the Numbers =").split()))
print(filter_even_num(user_input))