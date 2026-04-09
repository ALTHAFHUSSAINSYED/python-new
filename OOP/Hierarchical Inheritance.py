'''
CONCEPT: Hierarchical Inheritance - Multiple Children from One Parent
======================================================================
ANALOGY: Think of this like siblings in a family:
- Shape (parent) = Common family traits (color, basic draw method)
- Circle (child 1) = First sibling with unique drawing style
- Square (child 2) = Second sibling with unique drawing style

Real-world example:
- One parent teaches basic skills to ALL children
- Each child specializes in their own way
- Both children inherit color (from Shape) but override draw() differently

KEY: ONE parent, MULTIPLE children (siblings), each customizing inherited behavior

Create a base class Shape with a private attribute color and a method draw().
Create two derived classes Circle and Square, both inheriting from Shape.
Both derived classes should override the draw() method to print their specific shapes.
Demonstrate how both Circle and Square can access the draw() method.
'''
class Shape:  # Parent/Base class - general shape concept
    def __init__(self,color):  # Constructor with color parameter
        self.__color =color  # Private attribute - shape's color
        # ANALOGY: Family trait shared by all children (like family name)
        
    def draw(self):  # Method that children will override (customize)
        return "Drawing a shape"  # Generic drawing behavior
        # ANALOGY: Parent's basic way of doing something
        
    def get_color(self):  # Getter for private __color
        return self.__color  # Allows children to access parent's private data
        # Children use this to get color value

class Circle(Shape):  # First child class - inherits from Shape
    # Circle IS-A Shape (specialization)
    # Circle inherits __color and get_color() from Shape
    def draw(self):  # Override parent's draw() method (METHOD OVERRIDING)
        return f"Drawing a circle Shape of color {self.get_color()}"
        # Circle provides its OWN implementation of draw()
        # Uses inherited get_color() to access parent's private __color
        # ANALOGY: Child learned parent's skill but does it their own way

class Square(Shape):  # Second child class - also inherits from Shape
    # Square IS-A Shape (another specialization)
    # Square inherits __color and get_color() from Shape
    def draw(self):  # Override parent's draw() method (METHOD OVERRIDING)
        return f"Drawing a Square Shape of color {self.get_color()}"
        # Square provides DIFFERENT implementation than Circle
        # Both Circle and Square override same method differently!
        # ANALOGY: Second child learned same skill but has unique style

c = Circle("pink")  # Create Circle object with pink color
# Calls Shape.__init__("pink"), sets self.__color = "pink"
print(c.draw())  # Call Circle's overridden draw() method
# Output: "Drawing a circle Shape of color pink"
# Uses Circle's version of draw(), NOT Shape's generic version
# Demonstrates POLYMORPHISM - same method name, different behavior

s = Square("Red")  # Create Square object with red color
# Calls Shape.__init__("Red"), sets self.__color = "Red"
print(s.draw())  # Call Square's overridden draw() method
# Output: "Drawing a Square Shape of color Red"
# Uses Square's version of draw()

# Hierarchical Inheritance visualization:
#        Shape (parent)
#       /      \
#   Circle    Square
#  (child 1) (child 2)
#
# Both children inherit from same parent but customize behavior differently!
# This is POLYMORPHISM through METHOD OVERRIDING