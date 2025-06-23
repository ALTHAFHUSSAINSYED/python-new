# Write a function is_palindrome(s) that returns True if the string is a palindrome, otherwise False.
'''
#with ou input
def Is_palindrome(word):
    if word == word[::-1] :
        return True
    else :
        return False
print(Is_palindrome("althaf"))
'''

#with input
def Is_palindrome(word):
    if word.lower() == word.lower()[::-1]:
        return True
    else :
        return False
print(Is_palindrome(input("Enter the Word = ")))






