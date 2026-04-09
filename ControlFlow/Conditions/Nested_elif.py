'''
CONCEPT: Finding Eldest Person using Nested Conditions
=======================================================
ANALOGY: Think of this like a tournament - we compare ages to find the champion (eldest).
First, we check if John beats everyone. If not, check Smith. Then Ajay. Then Ravi.

This program compares 4 people's ages and determines who is the eldest using nested elif conditions.
'''

# Compare 4 persons' ages and find out the elder based on nested elif condition
john = int(input("Enter the John's Age = "))  # Take John's age input
smith = int(input("Enter the Smith's Age = "))  # Take Smith's age input
ajay = int(input("Enter the Ajay's Age = "))  # Take Ajay's age input
ravi = int(input("Enter the Ravi's Age = "))  # Take Ravi's age input

if john > smith and john > ajay and john > ravi:  # Check if John is older than ALL others
    print("John is Elder")  # John wins if he's older than Smith, Ajay, AND Ravi
elif smith > ajay and smith > ravi:  # Check if Smith is older than Ajay and Ravi (already know Smith >= John)
    print("Smith is Elder")  # Smith wins if older than both Ajay and Ravi
elif ajay > ravi:  # Check if Ajay is older than Ravi (already know Ajay >= Smith >= John)
    print("Ajay is Elder")  # Ajay wins if older than Ravi
elif ravi > ajay:  # Check if Ravi is older than Ajay (final comparison)
    print("Ravi is Elder")  # Ravi wins if older than Ajay

if john == smith and john == ajay and john == ravi:  # Separate check: are ALL ages equal?
    print("All have the same Age")  # Everyone is the same age (tie situation)