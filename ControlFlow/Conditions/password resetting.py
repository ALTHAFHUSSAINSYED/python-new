'''
CONCEPT: Password Matching with Case Sensitivity Check
=======================================================
ANALOGY: Think of this like a security lock with two keys. Both keys must match EXACTLY
(including uppercase/lowercase) to unlock. If they match in letters but not in case
(Password vs password), you get a warning to try again.

This program validates password confirmation:
- Passwords match exactly → Success!
- Passwords match but different case → Warning, retry
- Passwords don't match → Error, retry

Uses: casefold() method - converts string to lowercase for case-insensitive comparison
      while loop - repeats until passwords match exactly
'''

user_input = input("Enter the Password = ")  # Get first password input
user_input2 = input("Enter the password again = ")  # Get confirmation password input

while True:  # Infinite loop - continues until break statement is executed
    if user_input == user_input2:  # Check if both passwords match EXACTLY (case-sensitive)
        print("Password Matched.")  # Perfect match - passwords are identical
        break  # Exit the loop - password set successfully!
    
    elif user_input.casefold() == user_input2 or user_input == user_input2.casefold():
        # Check if passwords match when ignoring case (Password == password)
        # casefold() converts to lowercase for comparison (more aggressive than lower())
        print("Password matched ! but cases not matched", "Try Again !")  # Letters match but case doesn't
        user_input = input("Enter the Password = ")  # Ask for password again
        user_input2 = input("Enter the password again = ")  # Ask for confirmation again
    
    elif user_input != user_input2:  # Check if passwords are completely different
        print("Password was not matched!", "Try Again !")  # Passwords don't match at all
        user_input = input("Enter the Password = ")  # Ask for password again
        user_input2 = input("Enter the password again = ")  # Ask for confirmation again




