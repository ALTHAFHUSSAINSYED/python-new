item = 'memory card'
size = 32
price = 172.50
print('cost of',size,'GB',item,'price is $',price)
#output :- cost of 32 GB memory card price is $  172.5
#in the above output there are many gaps, to avoid we need to use c style printing.
# c style data type declarators :
#STIRNGS
# %s -> string

#INTEGERS
# %d - decimaL
# %i - integer
# %O - octal
# %X - Hexadecimal

#FLOAT
# %f - float
# %F - Float
# %g - general float
# %e -> exponent
# %E -> scientific

#c style printing format
print('cost of %dGB %s is $%g'%(size,item,price))
print('')

#c style conversion of decimal to integer, octa, hexa
data = 200
print('%d'%(data))
print('%i'%(data))
print("%o"%(data))
print("%x"%(data))

#similarly we can convert the float value to general float, exponent, scientific

#print statement with width
print('start %40d end'%(data)) # prints 200 value after much gap.

value = 23.50
#print statement of float value with digits before and after '.'
print('%2.5f'%(value))
#output :- 23.50000 -> 5 digits after '.'




