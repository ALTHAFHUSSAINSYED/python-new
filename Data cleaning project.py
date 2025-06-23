#remove special characters from the data and replace them with spaces
'''
#method1
Data = "Hi My $name is sing kumar i'am)from*kashmir@this^is!my?<bio?"
special_chars = "!@#$%^&*()_+-;:'<>,.?[]{}|~`"
for i in Data:
    if i in special_chars:
        Data = Data.replace(i," ")
print(Data)
'''
#method2
New_Data = "Hi My $name is sing kumar i'am)from*kashmir@this^is!my?<bio?"
clean_data = ""
for i in New_Data:
    if i.isalpha() or i.isspace():
        clean_data = clean_data + i
    else:
        clean_data = clean_data + " "
print(clean_data)


















