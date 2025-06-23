# ASCI CODES  OR UNI CODES :
'''
--> In programming every character stores in the form of numeric ASCI Code.
--> There are two methods in the ASCI Code which converts the ASCI Code to
Alphabets and Alphabets to Numeric ASCI Codes
--> ord() --> Method used to find the characters values
--> chr() --> Method used to find the ASCI Codes to  Characters
48 - 57 --> ===== - numbers(0-9)
65 - 90 --> ===== - capital letters(A-Z)
97 - 122 --> ==== - small letters(a-z)
Rest of the values reserved  for Special Characters
'''

print(ord("A"))
print(ord("z"))
print(chr(78))
print(chr(88))

for i in range (65,69):
    for j in range(97,102) :
        print(chr(j),end = " ")
    print(chr(i),end = " ")
    