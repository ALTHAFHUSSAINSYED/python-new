'''
CONCEPT: Gender Identification Program
=======================================
ANALOGY: Think of this like sorting mail - letters marked "M" go to the Male box,
letters marked "F" go to the Female box, anything else goes to "Others" box.

This program checks user input for gender (M/F) and handles both uppercase and lowercase.
Uses OR operator to check multiple conditions.
'''

# Check whether a person is male or female
gender = str(input("Enter the gender M/F (or) m/f = "))  # Take gender input and convert to string

if gender == 'M' or gender == 'm':  # Check if input is 'M' OR 'm' (uppercase or lowercase male)
    print("Gender is Male.")  # User entered M or m
elif gender == 'F' or gender == 'f':  # Check if input is 'F' OR 'f' (uppercase or lowercase female)
    print("Gender is Female.")  # User entered F or f
else:  # All other inputs (any character that's not M, m, F, or f)
    print("Gender is Others.")  # Handles non-binary, invalid input, or other gender identities

# IMPROVEMENT SUGGESTION: Use .upper() or .lower() for cleaner code:
# if gender.upper() == 'M':  # Converts input to uppercase before comparing
#     print("Gender is Male.")
# elif gender.upper() == 'F':
#     print("Gender is Female.")
# else:
#     print("Gender is Others.")

