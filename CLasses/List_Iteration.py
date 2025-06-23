#Write a Python program to iterate over a list using a loop.
'''
List = ["Althaf",24,2.34,True,False,"apple"]
for item in List :
    print(item)


#Write a Python program to iterate over a list using a loop by using user input.
user_input = int(input("Enter the elements = "))
List = []
for item in range (user_input) :
    element = input("Enter the elements = ")
    List.append(element)
print(List)

'''
#Write a Python program to iterate over a list using a loop by using user input.
def convert_value(value):
    """Convert input to int, float, or bool if possible."""
    if value.lower() == "true":
        return True
    elif value.lower() == "false":
        return False
    try:
        if "." in value:  # Check if it's a float
            return float(value)
        return int(value)  # If no decimal, try integer
    except ValueError:
        return value  # If conversion fails, keep it as a string

user_input = int(input("Enter the limit = "))
List = []

for i in range(user_input):
    element = input("Enter the element: ")
    List.append(convert_value(element))  # Convert before adding

print(List)
