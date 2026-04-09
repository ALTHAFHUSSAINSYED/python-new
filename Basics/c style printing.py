'''
🖨️ CONCEPT: C-Style (Printf-Style) Formatting in Python
========================================================
ANALOGY: Think of C-style formatting like a TEMPLATE with PLACEHOLDERS.
Imagine a form where you have blanks like "Name: ___", "Age: ___".
You fill those blanks with specific values. C-style formatting works the same way!

REAL-WORLD COMPARISON:
- Regular print() → Writing freestyle (spaces wherever Python decides)
- C-style formatting → Filling out a structured form (you control spacing)

FORMAT SPECIFIERS (Placeholders):
- %s → String (text)
- %d, %i → Integer (whole numbers)
- %f → Float (decimal numbers)
- %o → Octal (base-8)
- %x → Hexadecimal (base-16)
- %e, %E → Scientific notation (1.5e+10)
- %g → General float (auto chooses best format)

SYNTAX: "format string with %placeholders" % (values, go, here)
'''

item = 'memory card'  # Define item name as a string
size = 32  # Define memory size in GB
price = 172.50  # Define price as a float
print('cost of',size,'GB',item,'price is $',price)  # Regular print() using comma separator (creates unwanted spaces)
#output :- cost of 32 GB memory card price is $  172.5
#Problem in the above output: there are many EXTRA GAPS, to avoid we need to use c style printing.
# c style data type declarators :
#STRINGS
# %s -> string

#INTEGERS
# %d - decimal
# %i - integer
# %o - octal
# %x - hexadecimal

#FLOAT
# %f - float
# %F - Float
# %g - general float
# %e -> exponent
# %E -> scientific

#c style printing format
print('cost of %dGB %s is $%g'%(size,item,price))  # C-style formatting with % operator (no extra spaces)
print('')  # Print empty line

#c style conversion of decimal to integer, octa, hexa
data = 200  # Define integer value
print('%d'%(data))  # Print as decimal: 200
print('%i'%(data))  # Print as integer: 200
print("%o"%(data))  # Print as octal: 310
print("%x"%(data))  # Print as hexadecimal: c8

#similarly we can convert the float value to general float, exponent, scientific

#print statement with width
print('start %40d end'%(data))  # prints 200 value after much gap (40 character width, right-aligned)

value = 23.50  # Define float value
#print statement of float value with digits before and after '.'
print('%2.5f'%(value))  # Format: minimum 2 digits before decimal, exactly 5 digits after decimal
#output :- 23.50000 -> 5 digits after '.'




