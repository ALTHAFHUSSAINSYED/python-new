# Write a function check_password_strength(password) that checks if the password has at least:

'''
def check_password_strength(password):
    if str.lower(password) in password:
        pass
    elif str.upper(password) in password :
        pass
    elif password in range(1,1000) :
        pass
    elif "!" or "@" or "#" or "$" or "%" or "^" or "&" or "*" or "(" or ")" or "-" or "_" or "<" or "," or ">" or "?" in password :
        return " Password is Excellent"
    else :
        return "Password is weak"
print(check_password_strength(input("Enter the Password = ")))
'''
'''
import string
password = input("Enter the Password = ")
special_chars = string.punctuation

has_upperchar = any(char.isupper() for char in password)
has_lowerchar = any(char.islower() for char in password)
has_digit = any(char.isdigit() for char in password)
has_specialchars = any(char in special_chars for char in password)
has_length = 8

if not has_upperchar:
    print("Password is weak : Missing uppercase character")
elif not has_lowerchar :
    print("Password is weak : Missing lowercase character")
elif not has_digit :
    print("Password is weak : Missing digits in password")
elif not has_specialchars :
    print("Password is weak : Missing special characters in password")
elif has_length > len(password):
    print("Password is weak : Minimum 8 characters required ")
else :
    print("Password is Excellent")

'''

import string # it is a built-in library useful to check the special_chars
def password_strength_checker(Password):
    special_chars = string.punctuation
    has_upperchar = any(char.isupper() for char in Password)
    has_lowerchar = any(char.islower() for char in Password)
    has_digit = any(char.isdigit() for char in Password)
    has_specialchars = any(char in special_chars for char in Password)
    has_length = 8
    if not has_upperchar:
        return "Password is weak : Missing uppercase character"
    elif not has_lowerchar:
        return "Password is weak : Missing lowercase character"
    elif not has_digit:
        return "Password is weak : Missing digits in password"
    elif not has_specialchars:
        return "Password is weak : Missing special characters in password"
    elif has_length > len(Password):
        return "Password is weak : Minimum 8 characters required "
    else:
        return "Password is Excellent"
print(password_strength_checker(input("Enter the Password = ")))


