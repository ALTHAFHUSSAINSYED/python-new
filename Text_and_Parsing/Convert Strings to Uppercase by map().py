"""
CONCEPT: Uppercase Converter using map() and lambda
Converts list of strings to uppercase using functional programming (map + lambda).
Think of applying a transformation to multiple items at once using a conveyor belt system.

ANALOGY: Like a factory assembly line where each item (word) passes through an uppercase
machine - "hello world python" → ["HELLO", "WORLD", "PYTHON"].

EXAMPLE: Input "hello world" → Output ['HELLO', 'WORLD']
"""

# Given a list of strings, return a new list where each string is converted to uppercase using map() and lambda.
def Convert_Strings_to_Uppercase(words):  # Function takes list of words
    return list(map(lambda char : char.upper(),words))  # Apply .upper() to each word using map()
    # map(function, iterable) applies function to each item in iterable
    # lambda char : char.upper() is anonymous function that converts to uppercase
    # list() converts map object to list: ["hello", "world"] → ["HELLO", "WORLD"]
user_input = input("Enter the Words = ").split()  # Get space-separated words from user
# .split() converts "hello world" → ["hello", "world"]
print(Convert_Strings_to_Uppercase(user_input))  # Convert and print uppercase list