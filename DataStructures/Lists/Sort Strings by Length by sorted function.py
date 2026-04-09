'''
CONCEPT: Sorting Strings by Length using sorted() and lambda
=============================================================
ANALOGY: Think of sorting words like organizing pencils by their length - shortest
to longest (ascending) or longest to shortest (descending).

sorted() with key=lambda allows us to sort by a custom criterion - in this case,
word length instead of alphabetical order.
'''

# Sort a list of strings by their length using sorted() and a lambda function.

# ASCENDING ORDER - shortest to longest
def sort_strings(words):  # Function to sort by length (ascending)
    sort_words = list(sorted(words,key =lambda word : len(word)))  # Sort by length
    # lambda word : len(word) calculates length of each word
    # sorted() uses these lengths to determine order
    # Example: ["apple", "kiwi", "banana"] → lengths [5, 4, 6] → ["kiwi", "apple", "banana"]
    return sort_words

user_input= list(input("Enter the Words = ").split())  # Get space-separated words
# Example: "apple kiwi banana" → ["apple", "kiwi", "banana"]
print(sort_strings(user_input))  # Display sorted by length ascending: ["kiwi", "apple", "banana"]


# DESCENDING ORDER - longest to shortest
def sort_strings(words):  # Function to sort by length (descending)
    sort_words = list(sorted(words,key =lambda word : len(word),reverse = True))  # Sort reversed
    # reverse = True reverses the sorting order (longest first)
    # Example: ["apple", "kiwi", "banana"] → ["banana", "apple", "kiwi"]
    return sort_words

user_input= list(input("Enter the Words = ").split())  # Get space-separated words
print(sort_strings(user_input))  # Display sorted by length descending: ["banana", "apple", "kiwi"]



