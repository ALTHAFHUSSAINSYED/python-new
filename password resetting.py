
user_input = input("Enter the Password = ")
user_input2 = input("Enter the password again = ")
while True:
    if user_input == user_input2:
        print("Password Matched.")
        break
    elif user_input.casefold() == user_input2 or user_input == user_input2.casefold():
        print("Password matched ! but cases not matched", "Try Again !")
        user_input = input("Enter the Password = ")
        user_input2 = input("Enter the password again = ")
    elif user_input != user_input2:
        print("Password was not matched!", "Try Again !")
        user_input = input("Enter the Password = ")
        user_input2 = input("Enter the password again = ")




