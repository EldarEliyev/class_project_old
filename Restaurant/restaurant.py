class Restaurant:
    def __init__(self, name, location, menu:list, rating, capacity, open_time, close_time):
        self.name = name
        self.location = location
        self.menu = menu
        self.rating = rating
        self.capacity = capacity
        self.reserved_tables = 0
        self.open_time = open_time
        self.closed_time = close_time

    def add_menu(self, menu):
        self.menu.append(menu)
        return self.menu
    
    def remove_menu(self, menu):
        if menu in self.menu:
            return self.menu.remove(menu)
        else:
            return "No menu"
        
    def update_rating(self, new_rating):
        self.rating = new_rating
        return self.rating
    
    def open_restaurant(self):
        return f"{self.name}: {self.open_time} is open."
    
    def close_restaurant(self):
        return f"{self.name}: {self.closed_time} is close."
    
    def reserve_table(self, number_of_guests):
        if number_of_guests <= 0:
            return "Qonaqlarin sayi duzgun deyil."
        
        elif self.reserved_tables + number_of_guests > self.capacity:
            return f"Restaranda yer qalmayib. Maksimum yer sayi: {self.capacity}"
        
        else:
            self.reserved_tables += number_of_guests
            return f"{number_of_guests} nefer ucun yer ayrildi. Qalan yer sayi: {self.capacity}"

class Waiter:
    def __init__(self, name, id_number, assigned_tables:list):
        self.name = name
        self.id_number = id_number
        self.assigned_tables = assigned_tables

    def assign_table(self, table_number):
        self.assigned_tables.append(table_number)
        return self.assigned_tables
    
    def remove_table(self, table_number):
        if table_number in self.assigned_tables:
            self.assigned_tables.remove(table_number)
            return self.assigned_tables
        else:
            return "No assigned table"
        
    def list_tables(self):
        return f"{self.assigned_tables}"
    
    def get_info(self):
       return f"Waiter name : {self.name}. Id number : {self.id_number}. Assigned tables : {self.assigned_tables}"

restaurant = Restaurant(name="Tasty Restaurant", location="Bakı", menu=["Pizza", "Burger"], rating=4.5, capacity=50, open_time="10:00 AM", close_time="10:00 PM")

print(restaurant.add_menu("Pasta"))
print(restaurant.remove_menu("Burger"))


print(restaurant.open_restaurant())
print(restaurant.close_restaurant())


waiter = Waiter(name="Ali", id_number="1234", assigned_tables=[1, 2])

print(waiter.assign_table(3))
print(waiter.remove_table(2))

print(waiter.get_info())