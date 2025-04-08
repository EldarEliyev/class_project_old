class Movie:
    def __init__(self, title, duration, price):
        self.title = title
        self.duration = duration
        self.price = price

    def get_movie_details(self):
        return f"Movie title : {self.title}. Movie duration: {self.duration}. Movie price: {self.price}"
    
    def __str__(self):
        return f"{self.title} - {self.duration} min - ${self.price}"


class Seat:
    def __init__(self, seat_number):
        self.seat_number = seat_number
        self.is_booked = False

    def book_seat(self):
        if not self.is_booked:
            self.is_booked = True
            return f"Seat {self.seat_number} booked successfully"
        else:
            return f"Seat {self.seat_number} is already booked."
        
    def cancel_booking(self):
        if self.is_booked:
            self.is_booked = False
            return "Booking cancelled!"
        else:
            return "No booking to cancel"
        
class Booking:
    def __init__(self, movie, seats, customer, total_price):
        self.movie = movie
        self.seats = seats
        self.customer = customer
        self.total_price = total_price
        self.is_booked = False

    def make_booking(self, number_of_seats):
        if self.is_booked == False:
            self.is_booked = True
            total_price = number_of_seats
            return f"Booking successful! Total price: ${total_price}"
        else:
            return "Booking failed! The seats are already booked."
        
    def cancel_booking(self):
        if self.is_booked:
            self.is_booked = True
            return self.is_booked
        else:
            return "No booked"
        
    def __str__(self):
        return f"Booking for {self.customer}. Movie: {self.movie.title}, Seats: {len(self.seats)}, Total price: ${self.total_price}"

        
class Cinema:
    def __init__(self, movies:list,  bookings:list):
        self.movies = movies
        self.seats = []
        self.bookings = bookings

    def add_movie(self, movie):
        self.movies.append(movie)
        return self.movies
    
    def add_seat(self, seat):
        self.seats.append(seat)
        return self.seats
    
    def get_available_movies(self):
        return self.movies
    
    def get_available_seats(self):
        return self.seats
    
    def view_bookings(self):
        return self.bookings
movie1 = Movie("The Matrix", 120, 15)
movie2 = Movie("Inception", 148, 18)

seat1 = Seat(1)
seat2 = Seat(2)

movies_list = [movie1, movie2]
seats_list = [seat1, seat2]

cinema = Cinema(movies_list, [])

cinema.add_movie(movie1)
cinema.add_movie(movie2)
cinema.add_seat(seat1)
cinema.add_seat(seat2)

print("Available Movies:")
for movie in cinema.get_available_movies():
    print(movie)

booking = Booking(movie1, [seat1, seat2], "Sara", 30)

print(booking.make_booking(2))

print("Bookings in cinema:")
for booking in cinema.view_bookings():
    print(booking)







