"""
CONCEPT: Anagram Detector
Checks if two phrases are anagrams (same letters rearranged, ignoring punctuation/spaces).
Think of word puzzles where you rearrange letters to form different words/phrases.

ANALOGY: Like Scrabble tiles - "listen" and "silent" use the same tiles (letters) just
rearranged. This program checks if two phrases use identical letter tiles.

EXAMPLE: "Snooze Alarm" and "Alas, no more Z's" → both have same letters → Anagram!
"""

'''
# METHOD 1: Using sorted() - compares alphabetically sorted letters
user_input1 = input("Enter the phrase1 : ").lower() #Snooze Alarm !
user_input1 = user_input1.translate(str.maketrans("","",",.!,' ")) #Alas,no more Z's
user_input2 = input("Enter the Phrase2 : ").lower()
user_input2 = user_input2.translate(str.maketrans("","",".!,' "))
print(user_input1)
print(user_input2)

if sorted(user_input1) == sorted(user_input2) :
    print("Anagram !")
else:
    print("Not Anagram !")

# METHOD 2: Using Counter - counts frequency of each character
from collections import Counter
user_input1 = input("Enter the phrase1 : ").lower() #Snooze Alarm !
user_input1 = user_input1.translate(str.maketrans("","",",.!,' ")) #Alas,no more Z's
user_input2 = input("Enter the Phrase2 : ").lower()
user_input2 = user_input2.translate(str.maketrans("","",".!,' "))
print(user_input1)
print(user_input2)

if Counter(user_input1) == Counter(user_input2) :
    print("Anagram !")
else:
    print("Not Anagram !")
'''

# METHOD 3: Manual character-by-character count comparison
str1 = input("Enter the word = ").lower().translate(str.maketrans("","","!$.,' "))  # Get first phrase, convert to lowercase, remove punctuation
str2 = input("Enter the word = ").lower().translate(str.maketrans("","","!,.$' "))  # Get second phrase, convert to lowercase, remove punctuation

for x in str1:  # Loop through each character in first string
    if x.isalpha():  # Check if character is a letter (ignore non-alphabetic chars)
        if str1.count(x) != str2.count(x):  # Compare frequency of character x in both strings
            print("Not Anagram !")  # If counts differ, not an anagram
            break  # Exit loop early
else:  # Executes if loop completes without break (all character counts match)
    print("Anagram !")  # All letters have same frequency → Anagram!



