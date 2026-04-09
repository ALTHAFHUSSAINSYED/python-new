"""
CONCEPT: Vowel Counter
Counts how many vowels (a, e, i, o, u) appear in a user-provided string.
Think of scanning text to identify and count specific characters of interest.

ANALOGY: Like sorting letters into vowel and consonant piles - go through each letter,
check if it's a vowel (a, e, i, o, u), and keep count of how many vowels you find.

EXAMPLE: Input "hello" → finds 'e', 'o' → count = 2
"""

# Write a Python program to count the number of vowels in a string

user_input = input ("Enter the String = ")  # Get string from user (e.g., "programming")
List = ['a', 'e', 'i', 'o', 'u']  # Define list of vowels to check against (lowercase only)
count = 0  # Initialize vowel counter to 0
for each_char in user_input :  # Loop through each character in input string
    if each_char in List :  # Check if current character is a vowel (in vowel list)
        print(each_char, "is a Vowel")  # Print message identifying the vowel
        count += 1  # Increment vowel counter (found one more vowel)
print("Total count of vowels in the string is = ",count)  # Print final count of all vowels found
