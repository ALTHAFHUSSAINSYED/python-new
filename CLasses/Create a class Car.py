#Assignment 3: Car Showroom
'''
Create a class Car
Instance variables: brand, model, price
Class variable: showroom_name
Method: car_info() to display car details
Create 3 car objects and display their info.
'''

class Car:
    showroom_name = "CAR SHOWROOM"
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price
    def car_info(self):
        print(f"Car Info :\nShowroom Name: {Car.showroom_name}\nBrand : {self.brand}\nModel : {self.model}\nPrice : {self.price}")
car_audi_auto = Car("AUDI",2006,'$24000')
car_tesla_auto = Car("TESLA",2024,"$80000")
car_thar = Car("Mahindra",2022,"$9000")
car_audi_auto.car_info()
print()
car_tesla_auto.car_info()
print()
car_thar.car_info()