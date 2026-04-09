'''
CONCEPT: String Concatenation vs Addition
=========================================
ANALOGY: Think of strings as text blocks that glue together side-by-side (concatenation),
while numbers add mathematically. "7" + "8" joins the text → "78", but 7 + 8 adds → 15.
'''

a = "7"  # String containing character '7' (not number)
b = "8"  # String containing character '8' (not number)
c = "6"  # String containing character '6' (not number)
print(a+b+c)  # String concatenation: "7" + "8" + "6" → "786" (text joining, not math)
# + operator on strings glues them together
# To add mathematically: int(a) + int(b) + int(c) → 21