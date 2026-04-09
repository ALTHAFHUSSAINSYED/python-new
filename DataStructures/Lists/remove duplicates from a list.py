'''
CONCEPT: Removing Duplicates from Lists using Sets
===================================================
ANALOGY: Think of a set as a VIP party - no duplicate guests allowed! If someone
tries to enter twice, they're automatically denied. Converting a list to a set
removes all duplicates instantly.

Set = unordered collection with NO duplicate elements.
'''

# Write a Python program to remove duplicates from a list

# APPROACH 1: Simple method (commented)
'''
List = list(input("Enter the Elements = ").split())  # Get elements from user
print(list(set(List)))  # Convert to set (removes duplicates) then back to list
'''

# APPROACH 2: Merge two lists and remove duplicates (commented)
'''
def duplicate_values_list(List1,List2):  # Function to merge and remove duplicates
    removed_duplicate_list = list(set(List1 + List2))  # Merge lists, convert to set, back to list
    return removed_duplicate_list

def convert_values(value):  # Helper to convert strings to proper types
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

# APPROACH 3: Manual input collection (commented)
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
for i in range(limit):  # Loop to collect first list elements
    item1 = input("Enter the Elements = ")
    user_input1.append(convert_values(item1))
for j in range(limit):  # Loop to collect second list elements
    item2 = input("Enter the Elements = ")
    user_input1.append(convert_values(item2))
print(duplicate_values_list(user_input1,user_input2))
'''

# APPROACH 4: Active implementation with type conversion
def duplicate_elements_list(List1,List2):  # Function to merge two lists and remove duplicates
    removed_duplicate_elements_list = list(set(List1+List2))  # Merge, convert to set, back to list
    # List1 + List2 concatenates lists
    # set() removes all duplicates (keeps only unique elements)
    # list() converts set back to list
    # Example: [1,2,3] + [2,3,4] → [1,2,3,2,3,4] → {1,2,3,4} → [1,2,3,4]
    return removed_duplicate_elements_list

def converted_values(value):  # Helper function to convert strings to appropriate types
    if isinstance(value,str): # Only convert if it's a string (safety check)
        if value.lower() == "true" :  # Convert "true" string to boolean True
         return True
        if value.lower() == "false" :  # Convert "false" string to boolean True (NOTE: bug! should be False)
         return True  # BUG: Should return False, not True
        try :
           if "." in value :  # Check for decimal point
               return  float(value)  # Convert to float (e.g., "3.14" → 3.14)
           return int(value)  # Convert to integer (e.g., "42" → 42)
        except ValueError:  # If conversion fails
           return value  # Keep as string

user_input1 = input("Enter the Elements = ").split()  # Get first list from user
# Example: "1 2 3 2 5" → ["1", "2", "3", "2", "5"]
user_input2 = input("Enter the Elements = ").split()  # Get second list from user
# Example: "3 4 5 6" → ["3", "4", "5", "6"]

user_input1 = [converted_values(item1) for item1 in user_input1]  # Convert strings to proper types
# ["1", "2", "3", "2", "5"] → [1, 2, 3, 2, 5]
user_input2 = [converted_values(item2) for item2 in user_input2]  # Convert strings to proper types
# ["3", "4", "5", "6"] → [3, 4, 5, 6]

print(duplicate_elements_list(user_input1,user_input2))  # Display merged list without duplicates
# [1, 2, 3, 2, 5] + [3, 4, 5, 6] → [1, 2, 3, 4, 5, 6] (duplicates removed)



