class Air:
    def __init__(self, temperature, humidity, pressure, wind_speed, wind_direction, air_quality, altitude, location):
        self.temperature = temperature
        self.humidity = humidity
        self.pressure = pressure
        self.wind_speed = wind_speed
        self.wind_direction = wind_direction
        self.air_quality = air_quality
        self.altitude = altitude
        self.location = location

    def update_conditions(self, temperature, humidity, pressure, wind_speed, wind_direction, air_quality):
        self.temperature = temperature
        self.humidity = humidity
        self.pressure = pressure
        self.wind_speed = wind_speed
        self.air_quality = air_quality
        print(self.temperature)
        print(self.humidity)
        print(self.pressure)
        print(self.wind_speed)
        print(self.wind_direction)
        print(self.air_quality)


    def is_good_quality(self):
        if self.air_quality == "Good":
            return "Air is good"
        else:
            return "Air  is no good"
        
    def is_storm_possible(self):
        if self.wind_speed > 30 and self.pressure < 1010:
            return "High chance of storm"
        elif self.wind_speed > 20 and self.pressure < 1015:
            return "Moderate chance of storm"
        else:
            return "Low chance of storm"
        

    def calculate_feels_like(self):
        if self.temperature <=10:
            feels_like = self.temperature - (self.wind_speed * 0.7)
        elif self.temperature > 30:
            feels_like = self.temperature + (self.humidity * 0.2)
        else:
            feels_like = self.temperature
            return feels_like
        
    def get_wind_info(self):
        return self.wind_direction
    
    def increase_altitude(self, meters):
        self.altitude += meters
        return self.altitude
    
    def get_air_quality(self):
        return self.air_quality
    
    def display_conditions(self):
        return f"Air temperature: {self.temperature}. Air humidity: {self.humidity}. Air pressure: {self.pressure}. Air wind speed: {self.wind_speed}. Air wind direction : {self.wind_direction}. Air quality: {self.air_quality}. Air altitude: {self.altitude}. Air location: {self.location}"
    

air = Air(temperature=25, humidity=60, pressure=1015, wind_speed=15, wind_direction="North", air_quality="Good", altitude=500, location="Baku")


print(air.display_conditions())
print(air.is_good_quality())
print(air.is_storm_possible())
print(air.calculate_feels_like())
print(air.get_wind_info())
print(air.increase_altitude(100))
print(air.get_air_quality())
air.update_conditions(temperature=30, humidity=70, pressure=1005, wind_speed=35, wind_direction="South", air_quality="Moderate")










