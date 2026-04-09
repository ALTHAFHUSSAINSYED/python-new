'''
CONCEPT: Merging and Sorting Two Lists
=======================================
ANALOGY: Think of merging lists like combining two stacks of cards - you can either
1. Combine them and then shuffle/sort (simple method)
2. Merge them intelligently while maintaining order (efficient method)

This program demonstrates both approaches!
'''

# Write a Python function to merge two sorted lists into a single sorted list.

# APPROACH 1: Simple merge and sort
def merge_and_sort_lists(List1,List2):  # Function to merge and sort two lists
    print(f"sorted List1 is = ",sorted(List1))  # Display sorted List1
    print(f"sorted List2 is = ",sorted(List2))  # Display sorted List2
    merged_list = List1 + List2  # Concatenate lists using + operator
    final_sorted_list = sorted(merged_list)  # Sort the combined list
    return final_sorted_list

def convert_values(value):  # Helper function to convert strings to int/float
    try:
        if "." in value:  # Check if value contains decimal point
            return float(value)  # Convert to float (e.g., "3.14" → 3.14)
        return int(value)  # Convert to integer (e.g., "5" → 5)
    except ValueError:  # If conversion fails (e.g., "abc")
        return value  # Return as string

user_input1 = input("Enter the elements = ").split()  # Get first list from user
# Example: "5 2 8 1" → ["5", "2", "8", "1"]
user_input2 = input("Enter the elements = ").split()  # Get second list from user
# Example: "3 9 4" → ["3", "9", "4"]

user_input1 = [convert_values(item) for item in user_input1]  # Convert strings to numbers
# ["5", "2", "8", "1"] → [5, 2, 8, 1]
user_input2 = [convert_values(items) for items in user_input2]  # Convert strings to numbers
# ["3", "9", "4"] → [3, 9, 4]

print(merge_and_sort_lists(user_input1,user_input2))  # Display merged sorted list: [1, 2, 3, 4, 5, 8, 9]


# APPROACH 2: Efficient merge (two-pointer technique)
def merge_sorted_lists(list1, list2):  # Function using two-pointer method
    merged = []  # Empty list to store merged result
    i = j = 0  # Initialize two pointers (one for each list)
    
    # Compare elements from both lists and add smaller one
    while i < len(list1) and j < len(list2):  # While both lists have elements
        if list1[i] < list2[j]:  # If list1's current element is smaller
            merged.append(list1[i])  # Add list1's element to merged
            i += 1  # Move list1's pointer forward
        else:  # If list2's element is smaller or equal
            merged.append(list2[j])  # Add list2's element to merged
            j += 1  # Move list2's pointer forward
    
    merged.extend(list1[i:])  # Add remaining elements from list1 (if any)
    merged.extend(list2[j:])  # Add remaining elements from list2 (if any)
    merged = sorted(list1 + list2)  # Sort the merged list (ensures final sorted order)
    return merged

User_input1 = input("Enter the elements = ").split()  # Get first list
User_input2 = input("Enter the elements = ").split()  # Get second list
User_input1 = [convert_values(item) for item in User_input1]  # Convert to numbers
User_input2 = [convert_values(items) for items in User_input2]  # Convert to numbers
print(merge_sorted_lists(user_input1,user_input2))  # Display merged sorted list