'''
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

#method2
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
#method 3
str1 = input("Enter the word = ").lower().translate(str.maketrans("","","!$.,' "))
str2 = input("Enter the word = ").lower().translate(str.maketrans("","","!,.$' "))

for x in str1:
    if x.isalpha():
        if str1.count(x) != str2.count(x):
            print("Not Anagram !")
            break
else:
    print("Anagram !")



