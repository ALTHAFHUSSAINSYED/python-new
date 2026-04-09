'''
CONCEPT: Pass/Fail Checker for Multiple Subjects
=================================================
ANALOGY: Think of this like a relay race - to win, ALL runners must finish successfully.
Similarly, to pass, a student must score passing marks (≥35) in ALL three subjects.
If even one subject is below 35, the student fails the entire exam.

This program checks if a student passed or failed based on marks in 3 subjects.
Pass criteria: ALL subjects must have marks between 35-100 (inclusive).
Uses AND operator - ALL conditions must be True to pass.
'''

# Check if a student passed or failed based on taking 3 subjects marks
english_sub = int(input("Marks obtained in English = "))  # Take English marks input
math_sub = int(input("Marks obtained in Math = "))  # Take Math marks input
science_sub = int(input("Marks obtained in Science = "))  # Take Science marks input

if 35 <= english_sub <= 100 and 35 <= math_sub <= 100 and 35 <= science_sub <= 100:
    # Check if ALL three subjects have marks between 35-100
    # Uses chained comparison: 35 <= marks <= 100 (checks both lower and upper bounds)
    # AND operator: ALL three conditions must be True for overall True
    print("Passed")  # Student scored ≥35 in ALL subjects (no fails)
else:  # If ANY subject has marks < 35 OR marks > 100
    print("Failed")  # Student failed at least one subject or invalid marks entered

# Example scenarios:
# English=50, Math=60, Science=70 → Passed (all ≥35)
# English=30, Math=60, Science=70 → Failed (English < 35)
# English=50, Math=60, Science=120 → Failed (Science > 100, invalid)