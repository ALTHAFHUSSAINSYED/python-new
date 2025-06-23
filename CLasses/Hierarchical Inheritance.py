'''
Create a base class Shape with a private attribute color and a method draw().
Create two derived classes Circle and Square, both inheriting from Shape.
Both derived classes should override the draw() method to print their specific shapes.
Demonstrate how both Circle and Square can access the draw() method.
'''
class Shape:
    def __init__(self,color):
        self.__color =color
    def draw(self):
        return "Drawing a shape"
    def get_color(self):
        return self.__color
class Circle(Shape):
    def draw(self):
        return f"Drawing a circle Shape of color {self.get_color()}"
class Square(Shape):
    def draw(self):
        return f"Drawing a Square Shape of color {self.get_color()}"

c = Circle("pink")
print(c.draw())
s = Square("Red")
print(s.draw())