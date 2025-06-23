# Dictionary :

'''

# Dictionary -> it is an unordered collection of elements
                Every dictionary items is like a key value pairs
                keys must be immutable (cannot be changed)
                values must be mutable(changed)
                dictionary is mutable
                with the help of curly brackets {} we can declare the dictionary
                Eg :- dict_1 = {"Name" : "Althaf", "Age" : 20,
                      "Location" : "HYD", "Company" : "DXC"}
                       print(dict_1)
'''

dic_1 = dict () # dict is a dictionary key word
print(dic_1)
dic_1 = set() # set is a set key word
print(dic_1)

dict_1 = {"Name" : "Althaf", "Age" : 20,
"Location" : "HYD", "Company" : "DXC"}
print(dict_1)

#Access the values of keys in dict by two ways.

# First method.
print(dict_1["Location"])
print(dict_1["Name"])
print(dict_1["Age"])
print(dict_1["Company"])

# Second method.
print(dict_1.get("Location"))
print(dict_1.get("Name"))
print(dict_1.get("Age"))
print(dict_1.get("Company"))

#dictionary member check - > to check the values of dictionary present or not. True or False.
new_dic = {"Name" : "Althaf", "Age" : 20,
"Location" : "HYD", "Company" : "DXC"}
result = "HYD" in new_dic # False -> only checks the keys not their values.
result2 = "Age" in new_dic # True -> Age is a key present in the dictionary
print(result)
print(result2)

'''
# operations on dictionary
 
    * Adding a key-value pair -> adding new element in dictionary
    * Modifying existing value. -> modifying existing elements in dictionary
    * Deleting existing value.  -> deleting existing elements in dictionary.
'''

# Adding a key-value pair 

new_dic1 = {"Name" : "Althaf", "Age" : 20,
"Location" : "HYD", "Company" : "DXC"}
new_dic1 ["College"] = "SSN" # adding a new key-value pair.
print(new_dic1)

# Modifying a key-value pair
new_dic2 = {"Name" : "Althaf", "Age" : 20,
"Location" : "HYD", "Company" : "DXC"}
new_dic2 ["Age"] = 30 # modifying the age to 30 from 20.
print(new_dic2)

# Deleting existing key-value pair.
new_dic3 = {"Name" : "Althaf", "Age" : 20,
"Location" : "HYD", "Company" : "DXC"}
del new_dic3["Company"]
print(new_dic3)

'''
# Dictionary methods() :
  * dict.keys -> returns only the keys # dict is a user_defined variable given as a dictionary name.
  * dict.values -> returns only the values.
  * dict.items -> returns both key-value pairs of the dictionary.
'''
#Dictionay methods ()
new_dic4 = {"Name" : "Althaf", "Age" : 20,
"Location" : "HYD", "Company" : "DXC"}
print(new_dic4.keys()) # returns only the keys
print(new_dic4.values()) # returns only the values of the keys
print(new_dic4.items()) # returns both key and value as a key-pair.
print(new_dic4.copy())
print(new_dic4.update())
print(len(new_dic4))

for key in new_dic4.keys():
    print(key) # returns only keys
for value in new_dic4.values():
    print(value) # returns only values
for item in new_dic4.items():
    print(item) # returns both key-values as a key-value pair







