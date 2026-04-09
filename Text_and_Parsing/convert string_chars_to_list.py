"""
CONCEPT: String-to-List Character Conversion
Converts a string into a list where each character becomes a separate list element.
Think of breaking a word into individual letters stored in a collection.

ANALOGY: Like unpacking a word written on paper and placing each letter into separate
boxes - "CAT" becomes ['C', 'A', 'T'], with each letter in its own storage slot.

EXAMPLE: Input "hello" → Output ['h', 'e', 'l', 'l', 'o']
"""

# Write a Python program to convert a string into a list of its characters.
''''
# METHOD 1: Using built-in list() function (quick and easy)
user_input = input("Enter the String = ")
List = list(user_input)  # Convert string directly to list of characters
print(List)
'''

# METHOD 2: Manual conversion using loop and append
user_input = input ("Enter the String = ")  # Get string from user (e.g., "Python")
List = []  # Initialize empty list to store characters
for i in user_input :  # Loop through each character in string
    List.append(i)  # Add each character to list: 'P' → ['P'], then 'y' → ['P', 'y'], etc.
print(List)  # Print final list: ['P', 'y', 't', 'h', 'o', 'n']