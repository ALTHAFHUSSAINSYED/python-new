'''
CONCEPT: Creative Palindrome Generator
ANALOGY: Making word read same forwards/backwards by concatenation
'''
user_input = input("Enter the Word : ").lower().replace(" ","")  # Clean input
rev_user_input = user_input + user_input[::-1]  # Create palindrome: "race" + "ecar" = "raceecar"
# [::-1] reverses string
if user_input == user_input[::-1] or user_input == rev_user_input:  # Check if already palindrome
    print(f"{user_input} is a palin drome")  # Natural palindrome (like "racecar")
else:
    rev_user_input = user_input + user_input[::-1]  # Create palindrome by mirroring
    print(f"{rev_user_input} is a palindrome")  # Generated palindrome
# Example: "abc" → "abccba" (created palindrome)

