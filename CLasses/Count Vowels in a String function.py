# Write a function count_vowels(s) that returns the number of vowels in the string s.
'''
This method only checks whether vowels are there in string or not.
def count_vowels(s):
    count = 0
    if 'a'  in s:
        count += 1
    if 'e' in s:
        count += 1
    if 'i' in s:
        count += 1
    if 'o' in s:
        count += 1
    if 'u' in s:
        count += 1
    print(f"Total Number of vowels in a {s} String are = {count}")
count_vowels(input("Enter the String = "))
'''

def Count_vowels(S):
    count = 0
    tup = ('a','e','i','o','u')
    for each_char in S:
        if  each_char in tup :
            count += 1
    print(f"Total Number of vowels in a {S} String are = {count}")
Count_vowels(input("Enter the String = "))