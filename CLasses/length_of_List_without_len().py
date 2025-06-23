# Write a Python program to find the length of a list without using len().
List = ["ALTHAF", 23, 3.14, True, "Karthik"]
length = 0
print("length_function() = ",len(List))
for item in List:
    print(item)
    length += 1
print("Length of List = ",length)