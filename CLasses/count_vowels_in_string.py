# Write a Python program to count the number of vowels in a string

user_input = input ("Enter the String = ")
List = ['a', 'e', 'i', 'o', 'u']
count = 0
for each_char in user_input :
    if each_char in List :
        print(each_char, "is a Vowel")
        count += 1
print("Total count of vowels in the string is = ",count)
