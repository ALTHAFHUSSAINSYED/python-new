'''
Create a class Car with private attributes make, model, and speed.
Write setter methods set_make(), set_model(), and set_speed().
Add methods to accelerate and brake the car, modifying the speed.
Ensure speed cannot be set to a negative value.
use time module to delay b/w each method.
'''



import time

class Car:
    def __init__(self, make, model, speed=0):
        self.__make = make
        if model < 0 or speed < 0:
            raise ValueError("Model year and speed must be non-negative.")
        self.__model = model
        self.__speed = speed

    def set_make(self, make):
        self.__make = make

    def set_model(self, model):
        if model < 0:
            raise ValueError("Model year cannot be negative.")
        self.__model = model

    def set_speed(self, speed):
        if speed < 0:
            raise ValueError("Speed cannot be negative.")
        self.__speed = speed

    def get_speed(self):
        return self.__speed

    def accelerate(self, amount):
        if amount < 0:
            raise ValueError("Acceleration amount must be non-negative.")
        time.sleep(1)  # delay before action
        self.__speed += amount
        print("Accelerating... 🏎️💨")
        return self.__speed

    def brake(self, amount):
        if amount < 0:
            raise ValueError("Brake amount must be non-negative.")
        if amount > self.__speed:
            raise ValueError("Cannot brake more than current speed.")
        time.sleep(1)  # delay before action
        self.__speed -= amount
        print("Braking... 🏎️")
        return self.__speed

# Demo
if __name__ == "__main__":
    car = Car("Toyota", 2024, speed=50)
    print("Current speed:", car.get_speed())
    print("After accel:", car.accelerate(30))   # → 80
    print("After brake:", car.brake(60))        # → 20









