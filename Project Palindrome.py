user_input = input("Enter the Word : ").lower().replace(" ","")
rev_user_input = user_input + user_input[::-1]
if user_input == user_input[::-1] or user_input == rev_user_input:
    print(f"{user_input} is a palin drome")
else:
    rev_user_input = user_input + user_input[::-1]
    print(f"{rev_user_input} is a palindrome")

