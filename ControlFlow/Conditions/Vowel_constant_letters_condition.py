'''
CONCEPT: Vowel or Consonant Checker
====================================
ANALOGY: Think of the English alphabet like a team:
- Vowels (a, e, i, o, u) are the "captain team" - 5 special letters
- Consonants (all other letters) are the "regular team" - remaining 21 letters

This program checks if an input letter is a vowel or consonant using OR conditions.

NOTE: Vowels in English: A, E, I, O, U (and sometimes Y, but not checked here)
'''

# Check if the letter/alphabet is consonant or vowel
alphabets = str(input("Enter the Alphabet : "))  # Take single alphabet input and convert to string

if alphabets == 'a' or alphabets == 'e' or alphabets == 'o' or alphabets == 'u' or alphabets == 'i':
    # Check if input matches ANY vowel (a, e, i, o, u) - lowercase only
    print(alphabets, "is an Vowel")  # Letter is one of the 5 vowels
else:  # If not a vowel
    print(alphabets, "is a Constant")  # Letter is a consonant (NOTE: Typo - should be "Consonant")

# IMPROVEMENT SUGGESTION: Use 'in' operator for cleaner code:
# if alphabets.lower() in 'aeiou':  # .lower() handles both upper and lowercase
#     print(f"{alphabets} is a Vowel")
# else:
#     print(f"{alphabets} is a Consonant")
