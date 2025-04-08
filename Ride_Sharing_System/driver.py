class Driver:
    def __init__(self, name, car_model, rating, available):
        self.name = name
        self.car_model = car_model
        self.rating = rating
        self.available = available

    def set_availability(self,status):
        self.available = status
        return self.available
    
    def get_driver_details(self):
        return f"Driver name: {self.name}. Car Model: {self.car_model}. Driver rating: {self.rating}. Driver available: {self.available}"
    
class Rider:
    def __init__(self, name, pickup_location, destination):
        self.name = name
        self.pickup_location = pickup_location
        self.destination = destination

    def request_ride(self, driver:Driver):
        if driver.available:
            return "Surucu hazirdir"
        else:
            return "Surucu hazir deyil"
            
    def get_rider_details(self):
        return f"Rider name: {self.name}. Pickup location: {self.pickup_location}. Destination: {self.destination}"
    
class Ride:
    def __init__(self, driver, rider, fare, status):
        self.driver = driver
        self.rider = rider
        self.fare = fare
        self.status = status

    def start_ride(self):
        self.status = "Ride started"
        return "Car is ride"
    
    def end_ride(self):
        self.status = "Ride ended"
        return "Car is not in ride"


driver1 = Driver("Ali", "BMW X5", 4.5, True)
driver2 = Driver("Eldar", "Toyota Corolla", 4.7, False)

rider1 = Rider("Sara", "Bakı", "Sumqayıt")

print(rider1.request_ride(driver1))  
print(rider1.request_ride(driver2))  

driver1.set_availability(False)

print(rider1.request_ride(driver1))  

ride = Ride(driver1, rider1, 20, "Not started")

print(ride.start_ride())  
print(ride.end_ride())  







