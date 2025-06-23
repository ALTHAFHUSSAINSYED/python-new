# Given a list of strings, return a new list where each string is converted to uppercase using map() and lambda.
def Convert_Strings_to_Uppercase(words):
    return list(map(lambda char : char.upper(),words))
user_input = input("Enter the Words = ").split()
print(Convert_Strings_to_Uppercase(user_input))