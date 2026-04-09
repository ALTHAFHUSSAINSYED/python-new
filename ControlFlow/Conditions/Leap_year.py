'''
CONCEPT: Leap Year Checker
===========================
ANALOGY: Think of a leap year like a "catch-up year" for the calendar. Earth takes 
365.25 days to orbit the sun, so every 4 years we add an extra day (Feb 29) to catch up.
But there are special rules:
- Divisible by 4: Usually a leap year (like 2024)
- Divisible by 100: NOT a leap year (like 1900) - EXCEPTION!
- Divisible by 400: IS a leap year (like 2000) - EXCEPTION TO THE EXCEPTION!

Leap Year Rules:
1. If year is divisible by 400 → LEAP YEAR (e.g., 2000)
2. Else if year is divisible by 100 → NOT LEAP YEAR (e.g., 1900)
3. Else if year is divisible by 4 → LEAP YEAR (e.g., 2024)
4. Else → NOT LEAP YEAR (e.g., 2023)
'''

# Find if a year is Leap year or not
year = int(input("Enter the Year = "))  # Take user input and convert to integer

if year % 100 == 0 and year % 400 == 0:  # Check if divisible by 400 (century leap years: 2000, 2400)
    print(year, "This Year is a Leap Year.")  # Special case: century years divisible by 400 ARE leap years
elif year % 4 == 0 and year % 100 != 0:  # Check if divisible by 4 BUT NOT by 100 (normal leap years: 2024)
    print(year, "This Year is a Leap Year.")  # Regular leap year: divisible by 4, not a century year
else:  # All other years (not divisible by 4, or century years not divisible by 400)
    print(year, "This Year is not a Leap Year.")  # Examples: 2023, 1900

