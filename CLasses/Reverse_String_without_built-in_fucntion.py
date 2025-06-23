# Write a Python program to reverse a string without using built-in functions.

#Reversing String using built-in function -> String is immutable there is no built-in function.
user_input = input ("Enter the String = ")
reversed_String = user_input[::-1]
print( " " + reversed_String)
for each_char in user_input[::-1] :
    print(each_char, end = " ")



