# Write a Python program to remove duplicates from a list
'''
List = list(input("Enter the Elements = ").split())
print(list(set(List)))
'''

'''
def duplicate_values_list(List1,List2):
    removed_duplicate_list = list(set(List1 + List2))
    return removed_duplicate_list
def convert_values(value):
    if value.lower() == "true" :
        return True
    if value.lower() == "false":
        return False
    try :
        if "." in value :
            return float(value)
        return int(value)
    except ValueError:
        return value
user_input1 = input("Enter the Elements = ").split()
user_input2 = input("Enter the Elements = ").split()
user_input1 = [convert_values(item) for item in user_input1]
user_input2 = [convert_values(item1) for item1 in user_input2]
print(duplicate_values_list(user_input1,user_input2))
'''
'''
def duplicate_values_list(List1,List2):
    removed_duplicate_list = list(set(List1 + List2))
    return removed_duplicate_list
def convert_values(value):
    if value.lower() == "true" :
        return True
    if value.lower() == "false":
        return False
    try :
        if "." in value :
            return float(value)
        return int(value)
    except ValueError:
        return value
limit = int(input("Enter the limit = "))
user_input1 = []
user_input2 = []
for i in range(limit):
    item1 = input("Enter the Elements = ")
    user_input1.append(convert_values(item1))
for j in range(limit):
    item2 = input("Enter the Elements = ")
    user_input1.append(convert_values(item2))
print(duplicate_values_list(user_input1,user_input2))
'''
def duplicate_elements_list(List1,List2):
    removed_duplicate_elements_list = list(set(List1+List2))
    return removed_duplicate_elements_list
def converted_values(value):
    if isinstance(value,str): # Only convert if it's a string
        if value.lower() == "true" :
         return True
        if value.lower() == "false" :
         return True
        try :
           if "." in value :
               return  float(value)
           return int(value)
        except ValueError:
           return value
user_input1 = input("Enter the Elements = ").split()
user_input2 = input("Enter the Elements = ").split()
user_input1 = [converted_values(item1) for item1 in user_input1]
user_input2 = [converted_values(item2) for item2 in user_input2]
print(duplicate_elements_list(user_input1,user_input2))



