'''
CONCEPT: Encapsulation with Computed Properties
================================================
ANALOGY: Think of a rectangle drawn on paper:
- Private __length and __width = the actual measurements (data)
- Setters (set_length, set_width) = ability to change measurements with validation
- area() and perimeter() = calculated properties (computed from stored data)

This demonstrates:
1. Private attributes storing core data
2. Validation in constructor and setters
3. Computed properties - area and perimeter calculated on-the-fly
4. Separation of data storage vs. derived values

4. Rectangle Class:
Create a class Rectangle with private variables length and width.
Write setter methods set_length() and set_width(), ensuring both values cannot be negative.
Write methods to calculate and return the area and perimeter of the rectangle.
'''

class Rectangle:  # Rectangle class with private dimensions
    def __init__(self, length=0, width=0):  # Constructor with default values
        # Initialize private variables, ensuring non-negative values
        if length < 0 or width < 0:  # Validation at creation time
            raise ValueError("Length and width must be non-negative.")
            # ANALOGY: Can't have a rectangle with negative side lengths!
        self.__length = length  # Private attribute - length dimension
        self.__width = width  # Private attribute - width dimension

    def set_length(self, length):  # Setter for length with validation
        # Setter for length, disallowing negative values
        if length < 0:  # Check for invalid length
            raise ValueError("Length cannot be negative.")
            # Validation ensures data integrity
        self.__length = length  # Update private length if valid

    def set_width(self, width):  # Setter for width with validation
        # Setter for width, disallowing negative values
        if width < 0:  # Check for invalid width
            raise ValueError("Width cannot be negative.")
        self.__width = width  # Update private width if valid

    def area(self):  # Computed property - calculates area
        # Calculate and return the area
        return self.__length * self.__width  # Area = length × width
        # ANALOGY: If rectangle is 4×5, area is 20 square units
        # Not stored as attribute - computed when needed!

    def perimeter(self):  # Computed property - calculates perimeter
        # Calculate and return the perimeter
        return 2 * (self.__length + self.__width)  # Perimeter = 2(l + w)
        # ANALOGY: Total distance around rectangle's edges
        # If rectangle is 4×5, perimeter is 2(4+5) = 18 units


# Demonstration
if __name__ == "__main__":  # Only runs when file executed directly
    rect = Rectangle()  # Create rectangle with default 0×0 dimensions
    rect.set_length(4)  # Set length to 4 using setter
    rect.set_width(5)  # Set width to 5 using setter
    print("Area:", rect.area())         # Calculate and print area → 20
    # Area computed: 4 × 5 = 20
    print("Perimeter:", rect.perimeter())  # Calculate and print perimeter → 18
    # Perimeter computed: 2(4 + 5) = 18
    
    # Benefits of computed properties:
    # 1. If length changes, area automatically reflects new calculation
    # 2. No need to store redundant data (area, perimeter)
    # 3. Always consistent - area always matches current length×width




