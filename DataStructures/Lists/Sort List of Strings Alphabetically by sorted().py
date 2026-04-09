'''
CONCEPT: Sorting Strings Alphabetically using sorted() and lambda
==================================================================
ANALOGY: Think of sorted() as organizing books on a shelf by title - each book
(string) is compared and placed in alphabetical order (A to Z).

sorted() creates a NEW sorted list without modifying the original.
lambda key function tells sorted() HOW to compare elements.
'''

# Given a list of strings, use sorted() and lambda to sort them in alphabetical order.

def sort_list_of_strings_alphabatecally(words):  # Function to sort strings alphabetically
    return list(sorted(words,key = lambda char: char))  # Sort using lambda as key
    # sorted(words) sorts the list of strings
    # key = lambda char: char uses each string as-is for comparison
    # lambda char: char is identity function (returns input unchanged)
    # list() converts sorted result to list
    # Example: ["Khan", "Althaf", "Raj"] → ["Althaf", "Khan", "Raj"]

user_input = input("Enter the words = ").split()  # Get space-separated words
# Example: "Raj Althaf Khan karthik quereshi" → ["Raj", "Althaf", "Khan", "karthik", "quereshi"]

print(sort_list_of_strings_alphabatecally(user_input))  # Display sorted list
# output : ['Althaf', 'Khan', 'Raj', 'karthik', 'quereshi']
# Note: Uppercase letters come before lowercase in ASCII (A-Z before a-z)