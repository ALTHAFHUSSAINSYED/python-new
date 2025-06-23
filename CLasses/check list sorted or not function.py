# Write a Python function to check if a list is sorted.
def list_sorted_or_not(List):
    if List == sorted(List):
        return True
    else:
        return False
def convert_values(value):
    try:
        if "." in value:
            return float(value)
        return int(value)
    except ValueError :
        return value
user_input = list(input("Enter the elements = ").split())
user_input = [convert_values(i) for i in user_input]
print(list_sorted_or_not(user_input))
