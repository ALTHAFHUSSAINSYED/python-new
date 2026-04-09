'''
CONCEPT: Class Variables vs. Instance Variables
================================================
ANALOGY: Think of a library:
- library_name (class variable) = The library building name (same for ALL books)
- title, author, isbn (instance variables) = Unique to EACH book

Real-world example:
- All books in "City Library" share the library name
- Each book has its own title, author, and ISBN number

Class variable = Shared by ALL objects (like school name for all students)
Instance variable = Unique to EACH object (like student ID unique to each student)

#📝 Assignment 4: Library Management
'''
'''
Create a class Book
Instance variables: title, author, isbn
Class variable: library_name
Method: book_details() to print book info
Create 2 books and show the output.
'''
class Book:  # Book class with class and instance variables
    library_name = "NRT LIBRARY"  # Class variable - shared by ALL Book objects
    # Defined outside __init__, at class level
    # ANALOGY: The library building name - same for every book in the library
    # Access as: Book.library_name or self.library_name
    
    def __init__(self,title,author,isbn):  # Constructor for instance variables
        self.title = title  # Instance variable - unique to THIS book
        self.author = author  # Instance variable - unique to THIS book
        self.isbn = isbn  # Instance variable - unique to THIS book
        # ANALOGY: Each book has its own unique title, author, ISBN
        
    def book_details(self):  # Method to display book information
        print(f"Library Name: {Book.library_name}\nTitle : {self.title}\nAuthor : {self.author}\nISB NO: {self.isbn}")
        # Book.library_name - accessing class variable via class name
        # self.title, self.author, self.isbn - accessing instance variables

Rich_dad_poor_dad = Book("Rick Dad Poor Dad","Jackob",1009017892346)  # Create first book
# Instance variables: title="Rick Dad Poor Dad", author="Jackob", isbn=1009017892346
Good_Bad_Ugly = Book("Good Bad Ugly","Richardson",7280197365421)  # Create second book
# Instance variables: title="Good Bad Ugly", author="Richardson", isbn=7280197365421
# Both books share SAME library_name (class variable) but have different instance variables

Rich_dad_poor_dad.book_details()  # Display first book's details
# Output shows NRT LIBRARY (class variable) + unique book details
print()  # Blank line for spacing
Good_Bad_Ugly.book_details()  # Display second book's details
# Output shows NRT LIBRARY (class variable) + unique book details

# Key difference:
# Change class variable: Book.library_name = "New Library" affects ALL books
# Change instance variable: Rich_dad_poor_dad.title = "New Title" affects ONLY that book