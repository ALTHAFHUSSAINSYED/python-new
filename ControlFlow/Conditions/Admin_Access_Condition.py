'''
CONCEPT: Admin Access Control System
=====================================
ANALOGY: Think of this like a VIP club with a bouncer checking names on a list.
Only specific people (John, JOHN, smith, SMITH) are on the VIP list and get admin access.
Everyone else is denied entry.

This program checks if a person is authorized for admin access by comparing their name
against a whitelist of approved names. Handles both uppercase and lowercase variations.
'''

# Check whether the person is eligible for admin level access or not
person = str(input("Enter the Person Name : "))  # Take person's name input and convert to string

if person == "John" or person == "JOHN" or person == "smith" or person == "SMITH":
    # Check if person's name matches ANY of the authorized names (case-sensitive check)
    print("Admin Access Approved for", person)  # Person is on the authorized list
else:  # If name doesn't match any authorized names
    print("Admin Access not Approved for", person)  # Person is NOT authorized

# IMPROVEMENT SUGGESTION: Use .lower() or .upper() for cleaner code:
# authorized_users = ["john", "smith"]  # Store authorized names in a list (lowercase)
# if person.lower() in authorized_users:  # Convert input to lowercase and check if in list
#     print(f"Admin Access Approved for {person}")
# else:
#     print(f"Admin Access not Approved for {person}")
