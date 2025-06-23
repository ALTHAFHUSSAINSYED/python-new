'''
Create a base class Vehicle with a private attribute speed.
Create a derived class Car that inherits from Vehicle and adds an attribute model.
Create another class ElectricCar that inherits from Car and adds a method charge_battery().
Demonstrate how the ElectricCar class can access attributes and methods from Car and Vehicle.
'''


class Vehicle:
    def __init__(self, speed):
        self.__speed = speed

    def get_speed(self):
        return self.__speed

class Car(Vehicle):
    def __init__(self, speed, model):
        super().__init__(speed)
        self.model = model

class ElectricCar(Car):
    def charge_battery(self):
        return "Battery is recharging..."

    def demonstration(self):
        return (f"Electric car model: {self.model}, Speed: {self.get_speed()}.\n"
                "It accesses both Car and Vehicle class members through inheritance.")

# Create instance
E_car = ElectricCar(40, 2024)
print(E_car.charge_battery())
print(E_car.demonstration())





