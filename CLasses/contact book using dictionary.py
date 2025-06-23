# write a program to build contact book using dictionary.
Contact_book = {}
print(type(Contact_book))
limit = int(input("Enter the Limit of Contacts = "))
for i in range(limit):
    Name = input("Enter the Name of the Person = ")
    Number = int(input("Enter the Number of the Person = "))
    Contact_book[Name] = Number

print(Contact_book)

