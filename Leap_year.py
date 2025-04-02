# Find a year is Leap year or not ?
year = int(input("Enter the Year = "))

if year % 100 == 0 and year % 400 == 0 :
    print (year,"This Year is a Leap Year.")
elif year % 4 == 0 and year % 100 != 0 :
    print (year,"This Year is a Leap Year.")
else :
    print (year,"This Year is not a Leap Year.")

