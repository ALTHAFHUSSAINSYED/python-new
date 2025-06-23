'''
🧾 Python Inheritance Cheat Sheet:
| Function/Tool      | Purpose                                                   | Example                                                                 |
|--------------------|-----------------------------------------------------------|-------------------------------------------------------------------------|
| `super()`          | Access parent class methods/attributes                    | `super().__init__()`                                                   |
| `isinstance(obj, Class)` | Check if an object is an instance of a class or subclass | `isinstance(dog, Animal)` → `True`                                     |
| `issubclass(ClassA, ClassB)` | Check if ClassA inherits from ClassB                    | `issubclass(Dog, Animal)` → `True`                                     |
| `getattr(obj, "attr")` | Get the value of an attribute                          | `getattr(car, "wheels")`                                               |
| `hasattr(obj, "attr")` | Check if object has an attribute                        | `hasattr(dog, "bark")`                                                 |
| `dir(obj)`         | List all attributes/methods of an object (incl. inherited)| `dir(my_object)`                                                       |
| `type(obj)`        | Get the type/class of an object                           | `type(dog)` → `<class '__main__.Dog'>`                                 |
| `__mro__`          | View Method Resolution Order for class hierarchy          | `Class.__mro__` or `Class.mro()`                                       |
'''
class Animal:
    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):
        return super().speak() + " + Bark"

dog = Dog()
print(isinstance(dog, Dog))          # True
print(issubclass(Dog, Animal))       # True
print(getattr(dog, "speak")())       # Some sound + Bark
print(type(dog))                     # <class '__main__.Dog'>
print(dog.__class__.__mro__)         # (<class '__main__.Dog'>, <class '__main__.Animal'>, <class 'object'>)
