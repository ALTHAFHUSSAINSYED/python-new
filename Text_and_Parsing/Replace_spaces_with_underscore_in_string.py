"""
CONCEPT: Space-to-Underscore Replacement
Replaces all spaces in a string with underscores using the replace() method.
Think of formatting text for URLs or file names where spaces aren't allowed.

ANALOGY: Like converting "My Document.pdf" to "My_Document.pdf" - replacing spaces
with underscores to make it filename-friendly or URL-safe.

EXAMPLE: "ALTHAF HUSSAIN SYED" → "ALTHAF_HUSSAIN_SYED"
"""

# Write a Python program to replace all spaces in a string with underscores.

String = "ALTHAF HUSSAIN SYED IS A BOY "  # Original string with spaces
print(String.replace(" ","_"))  # Replace all spaces with underscores: "ALTHAF_HUSSAIN_SYED_IS_A_BOY_"

for each_char in String:  # Loop through each character (runs only once due to break)
    if " " in String :  # Check if space exists in entire string (always True on first iteration)
        print(String.replace(" ","_"))  # Print replaced string (same result as line above)
        break  # Exit loop immediately (makes loop pointless - should just use line 19 alone!)