class Human:
    def __init__(self, name, age, gender, height, weight, nationality, language, job, hobbies, energy_level, health_status,mood):
        self.name = name
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight
        self.nationality = nationality
        self.language = language
        self.job = job
        self.hobbies = hobbies
        self.energy_level = energy_level
        self.health_status = health_status
        self.mood = mood

    def eat(self, food):
        return f"{self.name} is eating {food}"
    
    def sleep(self, hours):
        return f"{self.name} is sleeping for {hours} hours"
    
    def work(self, task):
        return f"{self.name} is working on {task}"
    
    def exercise(self, activity):
        return f"{self.name} is doing {activity}"
    
    def speak(self, language):
        return f"{self.name} is speaking {language}"
    
    def learn(self, skill):
        return f"{self.name} is learning {skill}"
    
    def relax(self):
        return f"{self.name} is relaxing"   
    
    def get_info(self):
        return f"Human name: {self.name}. Human age: {self.age}. Human gender: {self.gender}. Human height: {self.height}. Human weight: {self.weight}. Human nationality: {self.nationality}. Human language: {self.language}. Human job: {self.job}. Human hobbies: {self.hobbies}. Human energy level: {self.energy_level}. Human health status: {self.health_status}. Human mood: {self.mood}"
    
    def update_health(self, health_status):
        self.health_status = health_status
        return f"{self.name}'s health status has been updated to {self.health_status}"
    
    def change_job(self, new_job):
        self.job = new_job
        return self.job
    

human = Human("John", 30, "Male", 180, 80, "English", "Spanish", "Programmer", ["Reading", "Writing"], 8, "Healthy", "Happy")

print(human.eat("Pizza"))
print(human.sleep(8))
print(human.work("Coding"))
print(human.exercise("Running"))
print(human.speak("English"))
print(human.learn("Python"))
print(human.relax())
print(human.get_info())
print(human.update_health("Healthy"))
print(human.change_job("Designer"))
