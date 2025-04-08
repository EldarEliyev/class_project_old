class Flight:
    def __init__(self, flight_number, origin, destination, available_seats, departure_time, arrival_time):
        self.flight_number = flight_number
        self.origin = origin
        self.destination = destination
        self.available_seats = available_seats
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.is_booked = True

    def get_flight_details(self):
        return f"Flight number: {self.flight_number}. Flight origin: {self.origin}. Flight Destination: {self.destination}. Flight available seats: {self.available_seats}. Flight departure time: {self.departure_time}. Flight arrival time: {self.arrival_time}"
    
    def update_available_seats(self, new_available_seats):
        self.available_seats = new_available_seats
        return self.available_seats
    
class Customer:
    def __init__(self, customer_name, email, phone_number):
        self.customer_name = customer_name
        self.email = email
        self.phone_number = phone_number

    def get_customer_details(self):
        return self.customer_name
    
    def book_ticket(self, flight:Flight):
        if flight.available_seats > 0:
            flight.available_seats -= 1
            return "Successfully is buy the ticket"
        else:
            return "No available seats on the flight. You cannot book a ticket"
        
    def cancel_ticket(self, flight:Flight):
        if flight.is_booked:
            flight.is_booked = False
            flight.available_seats += 1
            return "Bilet legv edildi."
        else:
            return "Bu ucus ucun hec bir bilet alinmamisdir."
        
class Ticket:
    def __init__(self, ticket_number, flight, customer, seat_number, price):
        self.ticket_number = ticket_number
        self.flight = flight
        self.customer = customer
        self.seat_number = seat_number
        self.price = price

    def generate_ticket(self):
     return (
        f"Ticket Number: {self.ticket_number}\n"
        f"Customer: {self.customer}\n"
        f"Flight Number: {self.seat_number}\n"
    )

class Reservation:
    def __init__(self, flights: list, customers: list, bookings: list):
        self.flights = flights
        self.customers = customers
        self.bookings = bookings

    def add_flight(self, flight):
        self.flights.append(flight)
        return self.flights
    
    def add_customer(self, customer):
        self.customers.append(customer)
        return self.customers
    
    def view_available_flights(self):
        return [flight.get_flight_details() for flight in self.flights]
    
    def view_customer_bookings(self, customer):
        customer_bookings = [booking['ticket'].generate_ticket() for booking in self.bookings if booking['customer'] == customer]
        if customer_bookings:
            return customer_bookings
        else:
            return "No bookings found for this customer."
        
    def cancel_reservation(self, ticket):
        for booking in self.bookings:
            if booking['ticket'] == ticket and booking['status'] == 'booked':
                booking['status'] = 'cancelled'
                return f"Reservation for ticket {ticket.ticket_number} has been cancelled successfully."
        return "Ticket not found or already cancelled"

flight1 = Flight("AA123", "New York", "Los Angeles", 100, "2025-06-01 10:00", "2025-06-01 13:00")
flight2 = Flight("BB456", "London", "Paris", 150, "2025-06-02 08:00", "2025-06-02 10:00")

customer1 = Customer("John Doe", "john@example.com", "123-456-7890")
customer2 = Customer("Jane Smith", "jane@example.com", "987-654-3210")

reservation_system = Reservation([flight1, flight2], [customer1, customer2], [])

customer1.book_ticket(flight1)
customer2.book_ticket(flight1)


ticket1 = Ticket("Ticket001", flight1, customer1, 1, 300)
ticket2 = Ticket("Ticket002", flight2, customer2, 2, 700)

print(ticket1.generate_ticket())
print(ticket2.generate_ticket())

print(reservation_system.view_customer_bookings(customer1))
print(reservation_system.view_customer_bookings(customer2))

print(reservation_system.cancel_reservation(ticket1))
print(reservation_system.cancel_reservation(ticket2))

print(f"Flight 1 available seats: {flight1.available_seats}")
print(f"Flight 2 available seats: {flight2.available_seats}")
