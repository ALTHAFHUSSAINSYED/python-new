'''
CONCEPT: Vaccine Efficiency Checker Function
=============================================
ANALOGY: Think of this like a vaccine rating system - like reviewing a product on Amazon.
Based on the efficiency percentage, it gives a verdict: bad, not bad, or good!

EFFICIENCY RANGES:
- Below 50%: Bad vaccine
- 50-75%: Not bad (acceptable)
- 75-100%: Good vaccine
'''

def vaccines(vac,efficiency):  # Function to evaluate vaccine quality
    if 50 <= efficiency <= 75 :  # Check if efficiency is between 50% and 75%
        # 50 <= efficiency checks if efficiency is at least 50%
        # efficiency <= 75 checks if efficiency is at most 75%
        # Both must be True for condition to pass
        print(f"{vac} is Not a bad vaccine,it has {efficiency}% efficiency!")
        
    elif 75 <= efficiency <= 100 :  # Check if efficiency is between 75% and 100%
        print(f"{vac} is a good vaccine,it has {efficiency}% efficiency!")
        
    else:  # Efficiency is below 50% (or above 100%, which shouldn't happen)
        print(f"{vac} is a bad vaccine,it has {efficiency}% efficiency!")

vaccines("co-vacine",40)  # Test with 40% efficiency
# Output: "co-vacine is a bad vaccine,it has 40% efficiency!"

# More examples:
# vaccines("Pfizer", 95)  → "Pfizer is a good vaccine,it has 95% efficiency!"
# vaccines("CovidShield", 65)  → "CovidShield is Not a bad vaccine,it has 65% efficiency!"

