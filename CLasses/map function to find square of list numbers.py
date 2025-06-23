#Given a list of numbers, return a new list with the square of each number.
def square(num):
    lambda_func = lambda x: x ** 2
    squared = list(map(lambda_func,num,))
    return squared
user_input = list(map(int,input("Enter the Numbers = ").split()))
print(square(user_input))


