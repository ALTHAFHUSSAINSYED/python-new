# Given a list of strings, use filter() and lambda to return only the strings that contain the letter 'a'.



def containing_strings_a(words):
    strings_containing_a = list(filter(lambda char: 'a' in char,words))
    return strings_containing_a
user_input = input("Enter the words = ").split()
print(containing_strings_a(user_input))
