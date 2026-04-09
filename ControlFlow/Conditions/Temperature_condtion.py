'''
CONCEPT: Temperature Classification
====================================
ANALOGY: Think of a thermometer like a traffic light:
- Below 32°F (0°C): Blue zone - Freezing (water turns to ice)
- 32-59°F: Green zone - Cold (need a jacket)
- 60-84°F: Yellow zone - Warm (comfortable)
- 85°F+: Red zone - Hot (need AC!)

This code classifies temperature based on Fahrenheit ranges:

Input: Temperature in Fahrenheit (e.g., 45)
Output: Temperature category
- temp <= 32°F → "Freezing"
- 32 < temp < 60°F → "Cold"
- 60 <= temp < 85°F → "Warm"
- temp >= 85°F → "Hot"

Approach: Temperature is checked in ascending order, starting with coldest (Freezing) 
and progressing to hottest (Hot)

ALTERNATIVE APPROACH (commented) - Using match-case (Python 3.10+):
Temperature = int(input("Enter the F% Celsius Temperature = "))
match Temperature:
    case _ if Temperature <= 32:
        print("Freezing")
    case _ if 32 <= Temperature < 60:
        print("Cold")
    case _ if 60 <= Temperature < 85:
        print("Warm")
    case _:
        print("Hot")
'''

temperature = int(input("Enter the Temperature = "))  # Take user input (Fahrenheit) and convert to integer

if temperature <= 32:  # Check if temperature is 32°F or below (freezing point of water)
    print("Freezing")  # Water freezes, ice forms
elif temperature > 32 and temperature < 60:  # Check if temperature is between 32-59°F
    print("Cold")  # Cold weather, need warm clothes
elif 60 < temperature < 85:  # Check if temperature is between 60-84°F
    print("Warm")  # Comfortable weather, light clothes
else:  # All other cases (temperature >= 85°F)
    print("Hot")  # Hot weather, need cooling
