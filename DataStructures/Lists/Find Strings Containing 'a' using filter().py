'''
CONCEPT: Filtering Strings Containing 'a' using filter() and lambda
====================================================================
ANALOGY: Think of filter() as a search function in your phone contacts - you type 'a'
and it shows only contacts with 'a' in their name. Each contact is checked one-by-one.

The 'in' operator checks if a character/substring exists within a string.
lambda creates a small function without needing a full def statement.
'''

# Given a list of strings, use filter() and lambda to return only the strings that contain the letter 'a'.



def containing_strings_a(words):  # Function to filter strings containing 'a'
    strings_containing_a = list(filter(lambda char: 'a' in char,words))  # filter() with lambda
    # lambda char: 'a' in char → anonymous function checking if 'a' exists in char
    # 'a' in char → returns True if 'a' is found anywhere in the string
    # filter() keeps only strings where lambda returns True
    # Example: ["apple", "boy", "cat"] → ["apple", "cat"]
    return strings_containing_a

user_input = input("Enter the words = ").split()  # Get space-separated words from user
# Example: "apple banana cherry mango" → ["apple", "banana", "cherry", "mango"]
# split() divides string at spaces into list of words
print(containing_strings_a(user_input))  # Display words containing 'a': ["apple", "banana", "mango"]
