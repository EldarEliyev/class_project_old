class Car:
    def __init__(self, make, model, year, color, mileage):
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.mileage = mileage

    def start(self):
        return f"{self.make} {self.model} is starting"
    
    def stop(self):
        return f"{self.make} {self.model} is stopping"
    
    def drive(self, distance):
        self.mileage += distance
        return f"{self.make} {self.model} has driven {distance} miles. Total mileage is now {self.mileage} miles."
    
    def display_info(self):
        return f"Car Info: {self.year} {self.make} {self.model}, Color: {self.color}, Mileage: {self.mileage} miles."
    
car = Car("Toyota", "Camry", 2020, "Blue", 15000)
print(car.start())
print(car.drive(100))
print(car.stop())
print(car.display_info())

