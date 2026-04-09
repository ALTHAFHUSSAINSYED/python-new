'''
CONCEPT: Dictionaries in Python
================================
ANALOGY: Think of a dictionary like a real dictionary or phone book - you look up a WORD (key)
to find its DEFINITION (value). Each key is unique and gives you direct access to its value.

DICTIONARY CHARACTERISTICS:
* UNORDERED collection (Python 3.7+ maintains insertion order)
* KEY-VALUE PAIRS - Every item is a pair: key → value
* KEYS must be IMMUTABLE (strings, numbers, tuples)
* VALUES can be MUTABLE (anything: lists, dicts, etc.)
* Dictionary itself is MUTABLE (can add/remove/modify)
* Defined using curly braces {} with key:value pairs

Example: {"Name": "Althaf", "Age": 20} 
         "Name" is key → "Althaf" is value
         "Age" is key → 20 is value
'''

# CREATING EMPTY DICTIONARY
dic_1 = dict ()  # dict() is dictionary keyword - creates empty dictionary
print(dic_1)  # {} - Empty dictionary

dic_1 = set()  # set() is SET keyword - creates empty SET (not dict!)
print(dic_1)  # set() - Empty set (different from empty dict)

# CREATING DICTIONARY WITH KEY-VALUE PAIRS
dict_1 = {"Name" : "Althaf", "Age" : 20,
"Location" : "HYD", "Company" : "DXC"}  # Dictionary with 4 key-value pairs
print(dict_1)  # {'Name': 'Althaf', 'Age': 20, 'Location': 'HYD', 'Company': 'DXC'}

# ========== ACCESSING VALUES - TWO METHODS ==========

# METHOD 1: Using square brackets [] - DIRECT ACCESS
print(dict_1["Location"])  # "HYD" - Access value using key
print(dict_1["Name"])  # "Althaf"
print(dict_1["Age"])  # 20
print(dict_1["Company"])  # "DXC"
# NOTE: If key doesn't exist, raises KeyError!

# METHOD 2: Using .get() method - SAFER ACCESS
print(dict_1.get("Location"))  # "HYD" - Same as dict_1["Location"]
print(dict_1.get("Name"))  # "Althaf"
print(dict_1.get("Age"))  # 20
print(dict_1.get("Company"))  # "DXC"
# ADVANTAGE: If key doesn't exist, returns None instead of error!

# DICTIONARY MEMBERSHIP CHECK - Checking if key exists
new_dic = {"Name" : "Althaf", "Age" : 20,
"Location" : "HYD", "Company" : "DXC"}
result = "HYD" in new_dic  # False - "HYD" is a VALUE, not a KEY
# 'in' operator only checks KEYS, not values!
result2 = "Age" in new_dic  # True - "Age" is a KEY present in dictionary
print(result)  # False
print(result2)  # True

'''
OPERATIONS ON DICTIONARY
========================
Three main operations:
1. ADDING a key-value pair - Add new element to dictionary
2. MODIFYING existing value - Change value of existing key
3. DELETING existing value - Remove key-value pair from dictionary
'''

# ADDING A NEW KEY-VALUE PAIR
new_dic1 = {"Name" : "Althaf", "Age" : 20,
"Location" : "HYD", "Company" : "DXC"}
new_dic1 ["College"] = "SSN"  # Add new key "College" with value "SSN"
print(new_dic1)  # Now has 5 key-value pairs (College added)

# MODIFYING AN EXISTING KEY-VALUE PAIR
new_dic2 = {"Name" : "Althaf", "Age" : 20,
"Location" : "HYD", "Company" : "DXC"}
new_dic2 ["Age"] = 30  # Change Age from 20 to 30
print(new_dic2)  # {'Name': 'Althaf', 'Age': 30, ...} - Age modified

# DELETING AN EXISTING KEY-VALUE PAIR
new_dic3 = {"Name" : "Althaf", "Age" : 20,
"Location" : "HYD", "Company" : "DXC"}
del new_dic3["Company"]  # Remove "Company" key and its value
print(new_dic3)  # Now has only 3 key-value pairs (Company removed)

'''
DICTIONARY METHODS
==================
Three essential methods for accessing dictionary contents:
1. dict.keys() - Returns all KEYS only
2. dict.values() - Returns all VALUES only
3. dict.items() - Returns KEY-VALUE PAIRS as tuples
'''

# DICTIONARY METHODS DEMONSTRATION
new_dic4 = {"Name" : "Althaf", "Age" : 20,
"Location" : "HYD", "Company" : "DXC"}

print(new_dic4.keys())  # dict_keys(['Name', 'Age', 'Location', 'Company']) - All keys
print(new_dic4.values())  # dict_values(['Althaf', 20, 'HYD', 'DXC']) - All values
print(new_dic4.items())  # dict_items([('Name', 'Althaf'), ('Age', 20), ...]) - Key-value pairs

print(new_dic4.copy())  # Creates shallow copy of dictionary
print(new_dic4.update())  # Returns None - used to update dict with another dict
print(len(new_dic4))  # 4 - Number of key-value pairs in dictionary

# ITERATING THROUGH DICTIONARY
for key in new_dic4.keys():  # Loop through all keys
    print(key)  # Prints: Name, Age, Location, Company

for value in new_dic4.values():  # Loop through all values
    print(value)  # Prints: Althaf, 20, HYD, DXC

for item in new_dic4.items():  # Loop through key-value pairs
    print(item)  # Prints: ('Name', 'Althaf'), ('Age', 20), etc. as tuples







