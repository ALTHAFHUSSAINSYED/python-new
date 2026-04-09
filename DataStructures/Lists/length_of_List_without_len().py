'''
CONCEPT: Finding List Length Without len() Function
====================================================
ANALOGY: Think of counting people in a room without a counter device - you walk through
and count each person one-by-one: "1, 2, 3...". That's what this loop does!

len() is the built-in function, but we can manually count by iterating through the list.
'''

# Write a Python program to find the length of a list without using len().

List = ["ALTHAF", 23, 3.14, True, "Karthik"]  # Mixed-type list (strings, int, float, bool)
length = 0  # Initialize counter to 0

print("length_function() = ",len(List))  # Show built-in len() result: 5

for item in List:  # Loop through each element in the list
    print(item)  # Display current item (ALTHAF, 23, 3.14, True, Karthik)
    length += 1  # Increment counter by 1 for each element
    # length = length + 1 (same thing)

print("Length of List = ",length)  # Display manual count: 5
# Both methods give same result: len() is faster, loop method is educational