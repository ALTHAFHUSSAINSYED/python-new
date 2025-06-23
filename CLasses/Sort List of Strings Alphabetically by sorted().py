# Given a list of strings, use sorted() and lambda to sort them in alphabetical order.

def sort_list_of_strings_alphabatecally(words):
    return list(sorted(words,key = lambda char: char))
user_input = input("Enter the words = ").split()
print(sort_list_of_strings_alphabatecally(user_input))
# output : ['Althaf', 'Khan', 'Raj', 'karthik', 'quereshi']