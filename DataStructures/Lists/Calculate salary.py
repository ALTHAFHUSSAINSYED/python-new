'''
CONCEPT: Calculating Weekly Salary from Daily Hours
====================================================
ANALOGY: Think of this like a time sheet - you worked different hours each day of the week,
and at the end you add them up and multiply by your hourly rate to get your paycheck.

This program demonstrates two approaches:
1. Manual loop to sum hours
2. Using built-in sum() function (cleaner!)
'''

# Calculate the salary of weekly working hours given in the list

# APPROACH 1: Manual summation using loop
Hours = input("Enter the daily hours per day of a week with space =").split()  # Get hours as strings
# Example: "8 6 7 8 5 0 0" → ["8", "6", "7", "8", "5", "0", "0"]
bucks = 70  # Pay rate: $70 per hour
total_week = 0  # Initialize total hours counter

for hr in Hours:  # Loop through each day's hours
    total_week += int(hr)  # Convert string to int and add to total
    # total_week = total_week + int(hr)

weekly_Bucks = total_week * bucks  # Calculate total salary (hours × rate)
print(f"Total income for {total_week}hours is = {weekly_Bucks}$")
# Example: 34 hours × $70 = $2,380


# APPROACH 2: Using sum() function (cleaner and Pythonic!)
Hours2 = [int(x) for x in input("Enter the daily hours per day of a week with space =").split()]
# List comprehension: converts each hour string to integer in one line
# Example: "8 6 7 8 5" → [8, 6, 7, 8, 5]

total_weeks = sum(Hours2)  # sum() adds all values in list automatically
bucks = 70  # Pay rate: $70 per hour
print(f'Total income for {total_weeks} is = {total_weeks * bucks}$')
# Example: sum([8, 6, 7, 8, 5]) = 34 hours → 34 × $70 = $2,380