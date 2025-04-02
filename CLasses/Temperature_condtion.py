'''
This code classifies the temperature based on specific ranges and outputs a corresponding status:
Input: The current temperature (e.g., 45).
If the temperature is below 32°F, it prints "Freezing".
If the temperature is between 32°F and 59°F (i.e., less than 60), it prints "Cold".
If the temperature is between 60°F and 84°F (i.e., less than 85), it prints "Warm".
If the temperature is 85°F or higher, it prints "Hot".
Approach: The temperature is checked in ascending order, starting with the coldest category (Freezing) and progressing to the hottest category (Hot), classifying the temperature into a specific range.

Temperature = int(input("Enter the F% Celsius Temperature = "))
match Temperature :
    case _ if Temperature <= 32  :
        print("Freezing")
    case _ if 32 <= Temperature < 60 :
        print("Cold")
    case _ if 60 <= Temperature < 85 :
        print("Warm")
    case _ :
        print("Hot")
'''

temperature = int(input("Enter the Temperature = "))
if temperature <= 32 :
    print("Freezing")
elif temperature > 32 and temperature < 60 :
    print("Cold")
elif 60 < temperature < 85 :
    print("Warm")
else :
    print("Hot")
