'''
CONCEPT: Building a Contact Book using Dictionary
==================================================
ANALOGY: Think of a dictionary as a real contact book - each person's NAME (key) is linked
to their PHONE NUMBER (value). You can quickly look up anyone by name!

Dictionary Perfect Use Case:
- Fast lookup by name
- Each name is unique (dictionary keys are unique)
- Can store name → number mapping efficiently
'''

# Write a program to build contact book using dictionary.

Contact_book = {}  # Initialize empty dictionary to store contacts
print(type(Contact_book))  # <class 'dict'> - Confirms it's a dictionary

limit = int(input("Enter the Limit of Contacts = "))  # Get number of contacts to add
# Example: Enter 3 → will ask for 3 contacts

for i in range(limit):  # Loop 'limit' times to collect contacts
    Name = input("Enter the Name of the Person = ")  # Get contact name (dictionary key)
    # Example: "Alice"
    Number = int(input("Enter the Number of the Person = "))  # Get phone number (value)
    # Example: 1234567890
    Contact_book[Name] = Number  # Add name-number pair to dictionary
    # Contact_book["Alice"] = 1234567890

print(Contact_book)  # Display complete contact book
# Example output: {'Alice': 1234567890, 'Bob': 9876543210, 'Charlie': 5555555555}
# Dictionary format: {key1: value1, key2: value2, ...}

