'''
CONCEPT: Finding Common Elements Between Two Lists
===================================================
ANALOGY: Think of two guest lists for different parties. Common elements are the people
who appear on BOTH lists - like friends invited to both parties.

This program shows three approaches:
1. Nested loops (manual checking) - like comparing each name one-by-one
2. Set intersection (& operator) - automatic common element finder
3. Function-based approach - reusable solution
'''

# 3.Write a Python program to find the common elements between two lists.

# APPROACH 1: Nested loops - Manual method
List1 = list(input("Enter the Elements = ").split())  # Get first list from user
# Example: "apple banana cherry" → ["apple", "banana", "cherry"]
List2 = list(input("Enter the Elements = ").split())  # Get second list from user
# Example: "banana mango cherry" → ["banana", "mango", "cherry"]

common_elements = []  # Empty list to store common elements
for item in List1:  # Loop through each element in first list
    for item2 in List2:  # For each element, check all elements in second list
        if item == item2 :  # If element found in both lists
          common_elements.append(item)  # Add to common list

print(common_elements)  # ["banana", "cherry"] from example above


# APPROACH 2: Set intersection - Python's efficient way!
List1 = list(input("Enter the Elements = ").split())  # Get first list from user
List2 = list(input("Enter the Elements = ").split())  # Get second list from user
print(list(set(List1) & set(List2)))  # & finds intersection (common elements)
# set(List1) converts list to set (removes duplicates)
# & operator finds common elements between two sets
# list() converts result back to list


# APPROACH 3: Reusable function for any two lists
def common_elements_of_Lists(List1,List2):  # Function accepting two lists as parameters
    common_elements = list(set(List1) & set(List2))  # Find intersection using sets
    return f"Common elements of lists : List1 and List2 are = {common_elements}"

user_input1 = list(input("Enter the Elements = ").split())  # Get first list
user_input2 = list(input("Enter the Elements = ").split())  # Get second list
print(common_elements_of_Lists(user_input1,user_input2))  # Display common elements

