'''
CONCEPT: Password Strength Checker
===================================
ANALOGY: Think of a password like a lock with multiple requirements - you need the right
combination of uppercase, lowercase, numbers, special characters, and length. Like a
multi-factor security check at an airport!

STRONG PASSWORD CRITERIA:
1. At least one uppercase letter (A-Z)
2. At least one lowercase letter (a-z)
3. At least one digit (0-9)
4. At least one special character (!@#$%^&*...)
5. Minimum 8 characters long

string.punctuation contains: !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
'''

# Write a function check_password_strength(password) that checks if the password has at least:

# APPROACH 1: Initial attempt (commented - has logical errors)
'''
def check_password_strength(password):
    if str.lower(password) in password:  # Incorrect logic
        pass
    elif str.upper(password) in password :
        pass
    elif password in range(1,1000) :  # Incorrect - password is string, not number
        pass
    elif "!" or "@" or "#" or "$" or "%" or "^" or "&" or "*" or "(" or ")" or "-" or "_" or "<" or "," or ">" or "?" in password :
        return " Password is Excellent"
    else :
        return "Password is weak"
print(check_password_strength(input("Enter the Password = ")))
'''

# APPROACH 2: Better approach with detailed feedback (commented)
'''
import string
password = input("Enter the Password = ")
special_chars = string.punctuation  # All special characters

has_upperchar = any(char.isupper() for char in password)  # Check for uppercase
has_lowerchar = any(char.islower() for char in password)  # Check for lowercase
has_digit = any(char.isdigit() for char in password)  # Check for digits
has_specialchars = any(char in special_chars for char in password)  # Check for special chars
has_length = 8  # Minimum required length

if not has_upperchar:  # Check each condition and give specific feedback
    print("Password is weak : Missing uppercase character")
elif not has_lowerchar :
    print("Password is weak : Missing lowercase character")
elif not has_digit :
    print("Password is weak : Missing digits in password")
elif not has_specialchars :
    print("Password is weak : Missing special characters in password")
elif has_length > len(password):  # Check if password is long enough
    print("Password is weak : Minimum 8 characters required ")
else :
    print("Password is Excellent")  # All criteria met!

'''

# APPROACH 3: Function-based password checker (best approach!)
import string  # Built-in library for string constants

def password_strength_checker(Password):  # Function to validate password strength
    special_chars = string.punctuation  # Get all special characters: !"#$%&'()*+...
    
    # Check each requirement using any() and generator expressions
    has_upperchar = any(char.isupper() for char in Password)  # At least one uppercase?
    # any() returns True if ANY character satisfies condition
    # Generator: (char.isupper() for char in Password) checks each char
    
    has_lowerchar = any(char.islower() for char in Password)  # At least one lowercase?
    has_digit = any(char.isdigit() for char in Password)  # At least one digit?
    has_specialchars = any(char in special_chars for char in Password)  # Special char?
    has_length = 8  # Minimum required length
    
    # Check each condition and return specific feedback
    if not has_upperchar:  # Missing uppercase letter
        return "Password is weak : Missing uppercase character"
    elif not has_lowerchar:  # Missing lowercase letter
        return "Password is weak : Missing lowercase character"
    elif not has_digit:  # Missing number
        return "Password is weak : Missing digits in password"
    elif not has_specialchars:  # Missing special character
        return "Password is weak : Missing special characters in password"
    elif has_length > len(Password):  # Too short (less than 8 characters)
        return "Password is weak : Minimum 8 characters required "
    else:  # All criteria met!
        return "Password is Excellent"

print(password_strength_checker(input("Enter the Password = ")))
# Example: "Pass123!" → "Password is weak : Minimum 8 characters required"
# Example: "Password123!" → "Password is Excellent" ✓


