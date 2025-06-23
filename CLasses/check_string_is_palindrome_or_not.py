# Write a Python program to check if a string is a palindrome.

String = input("Enter the input = ").lower().replace(" ","")
print(String)
palindrome = String[::-1]
print(palindrome)
if String == palindrome :
    print(String,"is a palindrome ")
else :
    print(String,"is not a palindrome ")

