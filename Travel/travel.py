class Travel:
    def __init__(self, destination, departure_date, return_date, activities:list):
        self.destination = destination
        self.departure_date = departure_date
        self.return_date = return_date
        self.activities = activities

    def add_activity(self, activity):
        self.activities.append(activity)
        return self.activities
    
    def remove_activity(self, activity):
        if activity in self.activities:
            self.activities.remove(activity)
            return self.activities
        else:
            return "Activity not found in the itinerary."
        
    def update_dates(self, departure_date, return_date):
        self.departure_date = departure_date
        self.return_date = return_date
        print(self.departure_date)
        print(self.return_date)

    def get_trip_details(self):
        return f"Destination : {self.destination}. Departure date: {self.departure_date}. Return date is: {self.return_date}. Activities: {self.activities}"
    
class Traveler:
    def __init__(self, name, email, passport_number):
        self.name = name
        self.email = email
        self.passport_number = passport_number
        self.travel = []

    def add_travel_plan(self, travel_plan):
        self.travel.append(travel_plan)
        return self.travel
    
    def remove_travel_plan(self, travel_plan):
        if travel_plan in self.travel:
            return self.travel.remove(travel_plan)
        else:
            return "No travel"
        
    def get_travel_plans(self):
        return f"{self.name}. {self.email}. {self.passport_number}"
    
    def update_personal_info(self, name, email, passport_number):
        self.name = name
        self.email = email
        self.passport_number = passport_number
        print(self.name)
        print(self.email)
        print(self.passport_number)



travel_plan1 = Travel("Paris", "2025-06-15", "2025-06-22", ["Eiffel Tower", "Louvre Museum"])
travel_plan2 = Travel("London", "2025-07-10", "2025-07-15", ["Big Ben", "London Eye"])

traveler = Traveler("John Doe", "johndoe@example.com", "A1234567")

traveler.add_travel_plan(travel_plan1)
traveler.add_travel_plan(travel_plan2)

print(traveler.get_travel_plans())

travel_plan1.add_activity("Seine River Cruise")
travel_plan1.remove_activity("Louvre Museum")

travel_plan1.update_dates("2025-06-16", "2025-06-23")
print(travel_plan1.get_trip_details())

traveler.update_personal_info("Jane Doe", "janedoe@example.com", "B7654321")