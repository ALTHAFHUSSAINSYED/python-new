# String Methods :

# Variable.isdigit()--> it checks whether all the characters in the string are digits or not.
a = "4567"
print(a.isdigit())

# lower() and upper()--> it convert uppercase to lowercase and lowercase to uppercase.
b = "ALTHAF HUSSAIN"
print(b.lower())
print(b.upper())

# Variable.replace("old value","New value")--> it replaces old characters with new characters
c = "Hello Althaf"
print(c.replace("Althaf","Hussain"))

# startswith() and endswith()--> to check the starting and ending characters of the string
d = "Hello He is Althaf"
print(d.startswith("Hello"))
print(d.endswith("Althaf"))

# strip()--> helps to remove white spaces in starting and ending positions.
a = "        SD.ALTHAF"
b = a.strip()
print(b)

# String Extended Slicing Variable[starting_index : ending_index : step or difference]
A = "HELLOMYNAMEISNICK"
print(A[0:-1:2])

# String Reversing by negative index.
A = "ALTHAF"
print(A[::-1])