'''
CONCEPT: Counting Vowels in a String
=====================================
ANALOGY: Think of vowels (a, e, i, o, u) as special VIP letters in a word. This function
counts how many VIPs are in the guest list (string). Like checking attendance at a party!

Two approaches:
1. Check IF vowels exist (presence) - commented version
2. Count HOW MANY of each vowel (frequency) - active version
'''

# Write a function count_vowels(s) that returns the number of vowels in the string s.

# APPROACH 1: Check presence only (commented) - NOT counting frequency
'''
This method only checks whether vowels are there in string or not.
def count_vowels(s):
    count = 0
    if 'a'  in s:  # Check if 'a' exists anywhere in string
        count += 1  # Adds 1 regardless of how many 'a's exist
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

# APPROACH 2: Count actual frequency of vowels
def Count_vowels(S):  # Function to count total vowel occurrences
    count = 0  # Initialize counter
    tup = ('a','e','i','o','u')  # Tuple of lowercase vowels
    # Using tuple is efficient for membership checking
    
    for each_char in S:  # Loop through each character in string
        if  each_char in tup :  # Check if character is a vowel
            count += 1  # Increment for EACH vowel found
    
    print(f"Total Number of vowels in a {S} String are = {count}")
    # Example: "Hello" → 'e' and 'o' → count = 2

Count_vowels(input("Enter the String = "))  # Get input and display result