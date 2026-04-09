'''
CONCEPT: Encapsulation with Time-Delayed Actions
=================================================
ANALOGY: Think of a car with a smart computer system:
- Private attributes (__make, __model, __speed) = internal car computer data
- Setter methods = control panel buttons to change settings
- accelerate/brake methods = pedals that gradually change speed (with delay)
- Validation = safety system preventing impossible actions (negative speed, etc.)

This demonstrates:
1. Private attributes with validation
2. Time delays using time.sleep() for realistic simulation
3. Business logic in methods (accelerate increases, brake decreases speed)
4. Error handling for invalid operations

Create a class Car with private attributes make, model, and speed.
Write setter methods set_make(), set_model(), and set_speed().
Add methods to accelerate and brake the car, modifying the speed.
Ensure speed cannot be set to a negative value.
use time module to delay b/w each method.
'''



import time  # Import time module for adding delays

class Car:  # Car class with encapsulation and validation
    def __init__(self, make, model, speed=0):  # Constructor with default speed=0
        self.__make = make  # Private attribute - car manufacturer
        if model < 0 or speed < 0:  # Validation - prevent invalid initial values
            raise ValueError("Model year and speed must be non-negative.")
            # ANALOGY: Like car refusing to start if odometer shows negative miles
        self.__model = model  # Private attribute - model year
        self.__speed = speed  # Private attribute - current speed in km/h or mph

    def set_make(self, make):  # Setter for car make/brand
        self.__make = make  # Update manufacturer name
        # No validation needed - any string is valid for make

    def set_model(self, model):  # Setter for model year with validation
        if model < 0:  # Check for invalid model year
            raise ValueError("Model year cannot be negative.")
        self.__model = model  # Update model year if valid

    def set_speed(self, speed):  # Setter for speed with validation
        if speed < 0:  # Speed can't be negative
            raise ValueError("Speed cannot be negative.")
        self.__speed = speed  # Update speed if valid

    def get_speed(self):  # Getter to read current speed
        return self.__speed  # Return current speed value

    def accelerate(self, amount):  # Method to increase speed
        if amount < 0:  # Acceleration amount must be positive
            raise ValueError("Acceleration amount must be non-negative.")
        time.sleep(1)  # 1 second delay - simulates gradual speed increase
        # ANALOGY: Like pressing gas pedal - car doesn't instantly jump to new speed
        self.__speed += amount  # Increase speed by acceleration amount
        print("Accelerating... 🏎️💨")  # Visual feedback
        return self.__speed  # Return new speed

    def brake(self, amount):  # Method to decrease speed
        if amount < 0:  # Brake amount must be positive
            raise ValueError("Brake amount must be non-negative.")
        if amount > self.__speed:  # Can't brake more than current speed
            raise ValueError("Cannot brake more than current speed.")
            # ANALOGY: Can't slow down by 100 km/h if only going 50 km/h
        time.sleep(1)  # 1 second delay - simulates gradual braking
        self.__speed -= amount  # Decrease speed by brake amount
        print("Braking... 🏎️")  # Visual feedback
        return self.__speed  # Return new speed

# Demo
if __name__ == "__main__":  # Only runs if file executed directly
    car = Car("Toyota", 2024, speed=50)  # Create car at 50 km/h
    print("Current speed:", car.get_speed())  # Display initial speed → 50
    print("After accel:", car.accelerate(30))   # Accelerate by 30 → 80
    # Waits 1 second, then speed becomes 80
    print("After brake:", car.brake(60))        # Brake by 60 → 20
    # Waits 1 second, then speed becomes 20









