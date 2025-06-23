# Write a Python program to check if an element exists in a list.
List = ["Althaf", 2, 3.14, 74/2, True, []]
def converted_values(value) :
    if value.lower() == "true" :
        return True
    elif value.lower() == "false" :
        return False
    try :
        if "." in value :
            return float(value)
        else :
            return int(value)
    except ValueError :
        return value

user_input = converted_values(input("Enter the elements to check the List for the elements = "))
if user_input in List :
    print(user_input,"element is there in the List")
else :
    print(user_input,"element is not there in the List")
