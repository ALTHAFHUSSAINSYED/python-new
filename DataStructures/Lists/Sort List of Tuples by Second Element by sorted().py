'''
CONCEPT: Sorting List of Tuples by Specific Element
====================================================
ANALOGY: Think of tuples as coordinate points (x, y). This sorts them not by x-value,
but by y-value! Like arranging points by height rather than horizontal position.

sorted() with lambda key allows us to specify WHICH part of tuple to use for sorting.
'''

# Given a list of tuples, use sorted() with lambda to sort the tuples by their second element.



def sorted_list_of_tuples(num):  # Function to sort tuples by second element
           return sorted(num,key = lambda x : x[1])  # Sort using second element (index 1)
           # lambda x : x[1] extracts second element from each tuple
           # x is a tuple like (3, 5), x[1] gets 5
           # sorted() uses these values (5, 7, 2...) to determine order
           # Example: [(3,5), (1,7), (4,2)] → sorted by 5,7,2 → [(4,2), (3,5), (1,7)]

# Alternative manual input method (commented):
#raw_input = input("Enter numbers for tuples (e.g., 1 2 3 4 for two tuples): ").split()
#print(len(raw_input))
# Convert input into tuples of two integers each
#user_input = [tuple(map(int, raw_input[i:i+2])) for i in range(0, len(raw_input), 2)]

user_input = list(map(int,input("Enter the Numbers = ").split()))  # Get integers from user
# Example: "3 5 1 7 4 2" → [3, 5, 1, 7, 4, 2]

List = []  # Empty list to store tuples

if len(user_input) % 2 != 0 :  # Check if length is odd
    print("Enter Only Even Number of length to compare !")  # Need pairs for tuples
else:
    for i in range(0, len(user_input), 2):  # Loop through pairs (step by 2)
        elements = (user_input[i], user_input[i + 1])  # Create tuple from consecutive elements
        # i=0: (3, 5), i=2: (1, 7), i=4: (4, 2)
        List.append(elements)  # Add tuple to list
    # List becomes: [(3, 5), (1, 7), (4, 2)]
    
    print(sorted_list_of_tuples(List))  # Sort by second element and display
    # Sorted by 5, 7, 2 → Output: [(4, 2), (3, 5), (1, 7)]





