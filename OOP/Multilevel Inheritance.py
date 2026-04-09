'''
CONCEPT: Multilevel Inheritance - Inheritance Chain (Grandparent → Parent → Child)
===================================================================================
ANALOGY: Think of this like a family tree with three generations:
- Vehicle (grandparent) = Basic transportation (has speed)
- Car (parent) = Inherits from Vehicle + adds model
- ElectricCar (child) = Inherits from Car (which already inherited from Vehicle) + adds charging

Real-world example:
Grandparent teaches Parent → Parent teaches Child → Child knows skills from ALL generations!
- ElectricCar knows about speed (from Vehicle via Car)
- ElectricCar knows about model (from direct parent Car)
- ElectricCar adds own feature (charge_battery)

KEY: Each class inherits from the ONE above it, creating a CHAIN

Create a base class Vehicle with a private attribute speed.
Create a derived class Car that inherits from Vehicle and adds an attribute model.
Create another class ElectricCar that inherits from Car and adds a method charge_battery().
Demonstrate how the ElectricCar class can access attributes and methods from Car and Vehicle.
'''


class Vehicle:  # Grandparent/Base class - most general
    def __init__(self, speed):  # Constructor with speed parameter
        self.__speed = speed  # Private attribute - vehicle's speed
        # ANALOGY: Basic characteristic ALL vehicles have (speed)

    def get_speed(self):  # Getter for private __speed
        return self.__speed  # Public access to private data
        # Allows child and grandchild classes to access speed

class Car(Vehicle):  # Parent class - inherits from Vehicle
    # Car IS-A Vehicle (specialization)
    def __init__(self, speed, model):  # Constructor takes Vehicle's speed + own model
        super().__init__(speed)  # Call Vehicle's __init__ to set speed
        # super() refers to parent class (Vehicle)
        # ANALOGY: Like saying "Dad, please handle the speed part"
        self.model = model  # Public attribute - car's model year
        # Car adds NEW attribute not in Vehicle

class ElectricCar(Car):  # Child class - inherits from Car (which inherits from Vehicle)
    # ElectricCar IS-A Car, and Car IS-A Vehicle (transitive inheritance)
    # ElectricCar inherits: __speed (from Vehicle), model (from Car), get_speed() (from Vehicle)
    # ANALOGY: Grandchild inherits from parent AND grandparent
    
    def charge_battery(self):  # ElectricCar's unique method
        return "Battery is recharging..."
        # Feature unique to electric cars, not in Car or Vehicle
        # ANALOGY: Skill grandchild learns that parents/grandparents didn't have

    def demonstration(self):  # Method showing access to ALL inherited members
        return (f"Electric car model: {self.model}, Speed: {self.get_speed()}.\n"
                "It accesses both Car and Vehicle class members through inheritance.")
        # self.model - inherited from Car (parent)
        # self.get_speed() - inherited from Vehicle (grandparent via Car)
        # ElectricCar has access to members from ENTIRE inheritance chain!

# Create instance
E_car = ElectricCar(40, 2024)  # Create ElectricCar with speed=40, model=2024
# When ElectricCar(40, 2024) runs:
# 1. ElectricCar doesn't have __init__ - looks in parent Car
# 2. Car.__init__ calls super().__init__(speed) - goes to Vehicle
# 3. Vehicle.__init__ sets self.__speed = 40
# 4. Back to Car.__init__, sets self.model = 2024
# Result: ElectricCar has BOTH __speed (from Vehicle) and model (from Car)

print(E_car.charge_battery())  # Call ElectricCar's own method
# Output: "Battery is recharging..."

print(E_car.demonstration())  # Call method that accesses inherited attributes
# Output shows model (from Car) and speed (from Vehicle via get_speed())
# ElectricCar demonstrates access to ALL THREE levels of inheritance!

# Inheritance chain visualization:
# Vehicle (speed) 
#    ↓ inherits
# Car (speed + model)
#    ↓ inherits  
# ElectricCar (speed + model + charge_battery)
# Each level adds functionality while keeping previous levels' features!





