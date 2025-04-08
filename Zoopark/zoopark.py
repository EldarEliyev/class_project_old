class Animal:
    def __init__(self, name, species, age, habitat, feeding_schedule):
        self.name = name
        self.species = species
        self.age = age
        self.habitat = habitat
        self.feeding_schedule = feeding_schedule

    def eat(self):
        return f"{self.name} is eating"
    
    def sleep(self):
        return f"{self.name} is sleeping.zZz"
    
    def display_info(self):
        return f"Animal name: {self.name}. Animal species: {self.species}. Animal age: {self.age}. Animal habitat: {self.habitat}. Animal Feeding schedule: {self.feeding_schedule}"
    
class Zookeeper:
    def __init__(self, name, id, assigned_animals):
        self.name = name
        self.id = id
        self.assigned_animals = assigned_animals

    def feed_animal(self, animal):
        if animal in self.assigned_animals:
            print(f"{self.name} has fed {animal.name}")
        else:
            print(f"{animal.name} is not assigned to {self.name}")

    def clean_habitat(self, animal):
        if animal in self.assigned_animals:
            print(f"{self.name} cleaned the habitat of {animal.name}")
        else:
            print(f"{animal.name} is not under {self.name}s care.")

    def check_animal_health(self, animal):
        if animal in self.assigned_animals:
            print(f"{self.name} checked the health of {animal.name}. Everything looks fine!")
        else:
            print(f"{animal.name} is not assigned to {self.name}.")

class Habitat:
    def __init__(self, habitat_name, capacity):
        self.habitat_name = habitat_name
        self.capacity = capacity
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)
        return self.animals
    
    def remove_animal(self, animal):
        if animal in self.animals:
            self.animals.remove(animal)
            return self.animals
        else:
            return "No animal found"

    def display_info(self):
        return f"Habitat name: {self.habitat_name}. Habitat capacity: {self.capacity}. Habitat animals: {', '.join([animal.name for animal in self.animals])}"

class Zoo:
    def __init__(self, name, location):
        self.name = name
        self.location = location
        self.animals = []
        self.habitats = []
        self.zookeepers = []

    def add_animal(self, animal):
        self.animals.append(animal)
        return self.animals
    
    def add_zookeeper(self, zookeeper):
        self.zookeepers.append(zookeeper)
        return self.zookeepers
    
    def add_habitat(self, habitat):
        self.habitats.append(habitat)
        return self.habitats
    
    def display_all_animals(self):
        return [animal.name for animal in self.animals]
    
    def assign_zookeeper(self, animal, zookeeper):
        animal.zookeeper = zookeeper
        print(f"{zookeeper.name} is now assigned to {animal.name}")
    
    def generate_reports(self):
        animal_names = [animal.name for animal in self.animals]
        zookeeper_names = [zookeeper.name for zookeeper in self.zookeepers]
        return f"Zoo: {self.name}, Location: {self.location}, Animals: {', '.join(animal_names)}, Habitats: {', '.join([habitat.habitat_name for habitat in self.habitats])}, Zookeepers: {', '.join(zookeeper_names)}"

class Visitor:
    def __init__(self, name):
        self.name = name
        self.ticket_number = None
        self.visit_date = None

    def buy_ticket(self, ticket_number, date):
        self.ticket_number = ticket_number
        self.visit_date = date
        print(f"{self.name}, your ticket is successfully bought! Ticket No: {self.ticket_number}, Date: {self.visit_date}")

    def view_animals(self, animals):
        print(f"{self.name} is viewing the following animals:")
        for animal in animals:
            print(f"- {animal.name}")


lion = Animal("Lion", "Panthera leo", 5, "Savannah", "9:00 AM, 1:00 PM, 6:00 PM")
elephant = Animal("Elephant", "Loxodonta", 10, "Grasslands", "8:00 AM, 2:00 PM")

zookeeper1 = Zookeeper("Alice", 101, [lion, elephant])

savannah = Habitat("Savannah", 10)
grassland = Habitat("Grasslands", 5)

zoo = Zoo("Wildlife Park", "New York")
zoo.add_animal(lion)
zoo.add_animal(elephant)
zoo.add_habitat(savannah)
zoo.add_habitat(grassland)
zoo.add_zookeeper(zookeeper1)

visitor1 = Visitor("John")
visitor1.buy_ticket("T123", "2025-06-01")
visitor1.view_animals(zoo.animals)

zookeeper1.feed_animal(lion)
zookeeper1.clean_habitat(elephant)
zookeeper1.check_animal_health(lion)

print(zoo.generate_reports())
