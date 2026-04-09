'''
CONCEPT: Class Variables for Shared Context
============================================
ANALOGY: Think of cars in a showroom:
- showroom_name (class variable) = The showroom building (same for ALL cars)
- brand, model, price (instance variables) = Unique specs for EACH car

Real-world example:
- All cars displayed at "Downtown AutoMall" (showroom_name = shared)
- Each car has unique brand, model year, and price (instance variables)

#Assignment 3: Car Showroom
'''
'''
Create a class Car
Instance variables: brand, model, price
Class variable: showroom_name
Method: car_info() to display car details
Create 3 car objects and display their info.
'''

class Car:  # Car class demonstrating class variable for shared context
    showroom_name = "CAR SHOWROOM"  # Class variable - shared by ALL Car objects
    # Defined at class level (not in __init__)
    # ANALOGY: The dealership name on the building - all cars sold here
    # Every car in inventory shares this showroom location
    
    def __init__(self,brand,model,price):  # Constructor for instance variables
        self.brand = brand  # Instance variable - car manufacturer (Audi, Tesla, etc.)
        self.model = model  # Instance variable - model year or name
        self.price = price  # Instance variable - unique price for this car
        # ANALOGY: Each car's price tag with unique details
        
    def car_info(self):  # Method to display car information
        print(f"Car Info :\nShowroom Name: {Car.showroom_name}\nBrand : {self.brand}\nModel : {self.model}\nPrice : {self.price}")
        # Car.showroom_name - class variable (same for all cars)
        # self.brand, self.model, self.price - instance variables (unique to this car)

car_audi_auto = Car("AUDI",2006,'$24000')  # Create Audi car object
# Instance variables: brand="AUDI", model=2006, price='$24000'
car_tesla_auto = Car("TESLA",2024,"$80000")  # Create Tesla car object
# Instance variables: brand="TESLA", model=2024, price="$80000"
car_thar = Car("Mahindra",2022,"$9000")  # Create Mahindra car object
# Instance variables: brand="Mahindra", model=2022, price="$9000"
# All 3 cars share showroom_name="CAR SHOWROOM" (class variable)

car_audi_auto.car_info()  # Display Audi's info
# Output: Showroom Name: CAR SHOWROOM (class variable - same for all)
#         Brand: AUDI, Model: 2006, Price: $24000 (instance variables - unique)
print()  # Blank line for formatting
car_tesla_auto.car_info()  # Display Tesla's info
# Output: Showroom Name: CAR SHOWROOM (class variable - same as Audi)
#         Brand: TESLA, Model: 2024, Price: $80000 (instance variables - different)
print()  # Blank line for formatting
car_thar.car_info()  # Display Mahindra's info
# Output: Showroom Name: CAR SHOWROOM (class variable - same as others)
#         Brand: Mahindra, Model: 2022, Price: $9000 (instance variables - unique)

# Use case demonstration:
# Car.showroom_name = "Premium Motors"  # Change showroom name
# car_audi_auto.car_info()  # Would show "Premium Motors"
# car_tesla_auto.car_info()  # Would also show "Premium Motors"
# car_thar.car_info()  # Would also show "Premium Motors"
# All cars instantly reflect showroom name change - power of class variables!