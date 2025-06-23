# Sort a list of strings by their length using sorted() and a lambda function.

# Ascending order
def sort_strings(words):
    sort_words = list(sorted(words,key =lambda word : len(word)))
    return sort_words
user_input= list(input("Enter the Words = ").split())
print(sort_strings(user_input))

# Descending order
def sort_strings(words):
    sort_words = list(sorted(words,key =lambda word : len(word),reverse = True))
    return sort_words
user_input= list(input("Enter the Words = ").split())
print(sort_strings(user_input))



