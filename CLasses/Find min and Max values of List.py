# Write a Python function to find the minimum and maximum values in a list.

def min_and_max_value(List):
    print(f"The minimum value of a List is =",min(List))
    print(f"The maximum value of a List is =",max(List))
user_input = input("Enter the Numbers = ").split()
user_input = [int(x) for x in user_input]
min_and_max_value(user_input)