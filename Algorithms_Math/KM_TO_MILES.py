'''
CONCEPT: Kilometers to Miles Converter
=======================================
ANALOGY: Think like converting currency:
- Kilometers = Euros
- Miles = Dollars
- Conversion rate = 0.621371 (1 km ≈ 0.621 miles)

Why conversion needed?
- USA uses miles (imperial system)
- Most world uses kilometers (metric system)
- Need conversion for international travel/communication

Conversion Formula: Miles = Kilometers × 0.621371

Example conversions:
- 10 km = 6.21 miles
- 100 km = 62.14 miles
- 1 km = 0.621 miles
'''

# TO convert KM to Miles just multiply KM with 0.621371
Kilometers = int(input("Enter the Kilometers ="))  # Get distance in kilometers
# ANALOGY: How many Euros do you have?

Miles =  (Kilometers * 0.621371)  # Convert to miles using conversion factor
# 0.621371 = number of miles in 1 kilometer
# ANALOGY: Multiplying Euros by exchange rate to get Dollars

print ("Kilometers to Miles = ",Miles)  # Display converted distance
# ANALOGY: Showing how many Dollars you get

# Example: 5 km
# Miles = 5 × 0.621371 = 3.106855 miles
