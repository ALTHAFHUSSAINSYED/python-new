# 3.Write a Python program to find the common elements between two lists.

List1 = list(input("Enter the Elements = ").split())
List2 = list(input("Enter the Elements = ").split())
common_elements = []
for item in List1:
    for item2 in List2:
        if item == item2 :
          common_elements.append(item)

print(common_elements)

List1 = list(input("Enter the Elements = ").split())
List2 = list(input("Enter the Elements = ").split())
print(list(set(List1) & set(List2)))

def common_elements_of_Lists(List1,List2):
    common_elements = list(set(List1) & set(List2))
    return f"Common elements of lists : List1 and List2 are = {common_elements}"
user_input1 = list(input("Enter the Elements = ").split())
user_input2 = list(input("Enter the Elements = ").split())
print(common_elements_of_Lists(user_input1,user_input2))

