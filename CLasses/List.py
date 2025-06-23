# Lists :
'''

 * List in python is a List data type
 * List is a mutable object and it is an ordered collection
 * In List we can store different data types together either a string,
   float, integer e.t.c
 * We can create list with the help of square brackets []
 * Syntax for the list is :
   -> List = ['Althaf', 24, 4.16, False]

# Exampe List Program
List = [" Althaf ", 24, 4.16, False]
print(f"Items of List are = {List} ")
print("printing only one value with the help of index in List =",List[0])
List[-1] = True
print("Modifying the boolean value in list = ",List)

#Adding New values to List by using append method
List = [" Althaf ", 24, 4.16, False]
List.append(True)
print(List)

# Sorting the elements in ascending or descending order by sort() method
# supports only with integer or float or within string.
List = ["ALTHAF","RAHUL","ravi","Rajesh"]
list = [12,89,23,2.18,3.0,24,24]
# list.sort() -> Ascending order
list.sort(reverse = True) # -> Descending order
List.sort()
print(List)
print(list)
'''
lists = [12,89,23,3,24,24]
print(lists.sort())
'''
lists.reverse()
print(lists.pop()) # -> if no index value given by default it remove last index value
print(lists)

# List concatination and repitation
List = ["ALTHAF","RAHUL","ravi","Rajesh"]
lists = [12,89,23,2.18,3.0,24,24]
print(lists + List )
print((lists + List) * 2)

#List items loop printing
List = ["ALTHAF","RAHUL","ravi","Rajesh"]
for i in List + lists:
    print(i)
'''