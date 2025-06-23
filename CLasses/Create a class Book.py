#📝 Assignment 4: Library Management
'''
Create a class Book
Instance variables: title, author, isbn
Class variable: library_name
Method: book_details() to print book info
Create 2 books and show the output.
'''
class Book:
    library_name = "NRT LIBRARY"
    def __init__(self,title,author,isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
    def book_details(self):
        print(f"Library Name: {Book.library_name}\nTitle : {self.title}\nAuthor : {self.author}\nISB NO: {self.isbn}")

Rich_dad_poor_dad = Book("Rick Dad Poor Dad","Jackob",1009017892346)
Good_Bad_Ugly = Book("Good Bad Ugly","Richardson",7280197365421)
Rich_dad_poor_dad.book_details()
print()
Good_Bad_Ugly.book_details()