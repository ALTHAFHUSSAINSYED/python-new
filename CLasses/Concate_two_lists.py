#Write a Python program to concatenate two lists.
List = ["Althaf", 3, 2.5, True, False, "Karthik"]
List2 = ["RAGHU", 34, 2.56, [], {}, "Maker"]
print(List + List2)

#Write a Python program to concatenate two userinput lists .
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

user_input = int(input("Enter the Limit of Elements = "))
user_input2 = int(input("Enter the Limit of Elements = "))

List = []
List2 = []
for item in range(user_input):
    elements = input("Enter the Elements = ")
    List.append(converted_values(elements))
print(List)
for item in range(user_input2) :
    elements = input("Enter the Elements = ")
    List2.append(converted_values(elements))
print(List2)
print()
print(List + List2)