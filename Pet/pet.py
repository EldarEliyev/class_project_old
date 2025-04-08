class Pet:
    def __init__(self, name, species, age, breed, health_status):
        self.name = name
        self.species = species
        self.age = age
        self.breed = breed
        self.health_status = health_status

    def feed(self):
        return f"{self.name} is feed eating"
    
    def play(self):
        return f"{self.name} his is play"
    
    def check_health(self):
        if self.health_status == "healthy":
            print("Pet is healthy")
        else:
            print("Pet is not healthy!")

    def change_breed(self, new_breed):
        self.breed = new_breed
        return self.breed
    
    def get_info(self):
        return f"Pet name: {self.name}. Pet species: {self.species}. Pet age: {self.age}. Pet breed: {self.breed}. Pet health status: {self.health_status}"
    

my_pet = Pet(name="Bobby", species="Dog", age=3, breed="Labrador", health_status="healthy")
print(my_pet.feed()) 
print(my_pet.play())
my_pet.check_health() 
print(my_pet.get_info())


my_pet.change_breed("Golden Retriever")
print(my_pet.get_info())