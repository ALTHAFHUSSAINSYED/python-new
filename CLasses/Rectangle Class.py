'''
4. Rectangle Class:
Create a class Rectangle with private variables length and width.
Write setter methods set_length() and set_width(), ensuring both values cannot be negative.
Write methods to calculate and return the area and perimeter of the rectangle.
'''

class Rectangle:
    def __init__(self, length=0, width=0):
        # Initialize private variables, ensuring non-negative values
        if length < 0 or width < 0:
            raise ValueError("Length and width must be non-negative.")
        self.__length = length
        self.__width = width

    def set_length(self, length):
        # Setter for length, disallowing negative values
        if length < 0:
            raise ValueError("Length cannot be negative.")
        self.__length = length

    def set_width(self, width):
        # Setter for width, disallowing negative values
        if width < 0:
            raise ValueError("Width cannot be negative.")
        self.__width = width

    def area(self):
        # Calculate and return the area
        return self.__length * self.__width

    def perimeter(self):
        # Calculate and return the perimeter
        return 2 * (self.__length + self.__width)


# Demonstration
if __name__ == "__main__":
    rect = Rectangle()
    rect.set_length(4)
    rect.set_width(5)
    print("Area:", rect.area())         # → 20
    print("Perimeter:", rect.perimeter())  # → 18




