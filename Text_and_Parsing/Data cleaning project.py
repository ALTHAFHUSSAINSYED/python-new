"""
CONCEPT: Data Cleaning - Remove Special Characters
Demonstrates removing special characters from text, replacing them with spaces.
Think of sanitizing user input or cleaning messy data for processing.

ANALOGY: Like washing dirty clothes - remove stains (special chars) and leave clean
fabric (letters and spaces). "Hi$My*Name!" becomes "Hi My Name " (clean text).

EXAMPLE: Input "Hi$there!" → Output "Hi there "
"""

#remove special characters from the data and replace them with spaces
'''
# METHOD 1: Using replace() with special character list (commented out)
Data = "Hi My $name is sing kumar i'am)from*kashmir@this^is!my?<bio?"
special_chars = "!@#$%^&*()_+-;:'<>,.?[]{}|~`"  # Define all special characters to remove
for i in Data:  # Loop through each character in data
    if i in special_chars:  # Check if character is a special character
        Data = Data.replace(i," ")  # Replace special character with space
print(Data)  # Print cleaned data
'''

# METHOD 2: Using isalpha() and isspace() checks (character filtering)
New_Data = "Hi My $name is sing kumar i'am)from*kashmir@this^is!my?<bio?"  # Original messy data
clean_data = ""  # Initialize empty string for clean result
for i in New_Data:  # Loop through each character
    if i.isalpha() or i.isspace():  # Check if character is letter or space
        clean_data = clean_data + i  # Keep letter/space as-is
    else:  # Character is special (not letter, not space)
        clean_data = clean_data + " "  # Replace special character with space
print(clean_data)  # Print cleaned data: "Hi My  name is sing kumar i am from kashmir this is my  bio "


















