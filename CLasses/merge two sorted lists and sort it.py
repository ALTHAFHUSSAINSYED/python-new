# Write a Python function to merge two sorted lists into a single sorted list.

def merge_and_sort_lists(List1,List2):
    print(f"sorted List1 is = ",sorted(List1))
    print(f"sorted List2 is = ",sorted(List2))
    merged_list = List1 + List2
    final_sorted_list = sorted(merged_list)
    return final_sorted_list
def convert_values(value):
    try:
        if "." in value:
            return float(value)
        return int(value)
    except ValueError:
        return value
user_input1 = input("Enter the elements = ").split()
user_input2 = input("Enter the elements = ").split()
user_input1 = [convert_values(item) for item in user_input1]
user_input2 = [convert_values(items) for items in user_input2]
print(merge_and_sort_lists(user_input1,user_input2))

def merge_sorted_lists(list1, list2):
    merged = []
    i = j = 0
    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1
    merged.extend(list1[i:])
    merged.extend(list2[j:])
    merged = sorted(list1 + list2)
    return merged
User_input1 = input("Enter the elements = ").split()
User_input2 = input("Enter the elements = ").split()
User_input1 = [convert_values(item) for item in User_input1]
User_input2 = [convert_values(items) for items in User_input2]
print(merge_sorted_lists(user_input1,user_input2))