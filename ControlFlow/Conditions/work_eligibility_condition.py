'''
CONCEPT: Work Eligibility Checker Based on Age
===============================================
ANALOGY: Think of this like the legal working age range - too young (under 18) means
still in school, too old (over 60) means retirement age, but between 18-60 is prime
working age!

This program checks if a person's age falls within the legal working age range (18-60).
Uses chained comparison operators (18 <= age <= 60) for range checking.
'''

# Check whether a person with age range is eligible for work or not
age = int(input("Enter the Age = "))  # Take age input and convert to integer

if 18 <= age <= 60:  # Check if age is between 18 and 60 (inclusive on both ends)
    # Chained comparison: checks if (age >= 18) AND (age <= 60) in one line
    print(age, "years aged person is eligible to work.")  # Person is in working age range
else:  # If age < 18 OR age > 60
    print(age, "years aged person is not eligible to work.")  # Too young (<18) or retired (>60)