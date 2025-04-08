class Event:
    def __init__(self, event_name, event_date, event_location, participants=None):
        if participants is None:
            participants = []
        self.event_name = event_name
        self.event_date = event_date
        self.event_location = event_location
        self.participants = participants

    def add_participant(self, participant):
        self.participants.append(participant)
        return self.participants
    
    def remove_participant(self, participant):
        if participant in self.participants:
            self.participants.remove(participant)
            return self.participants
        else:
            return "Participant not found in the list."
        
    def get_participants(self):
        return self.participants
    
    def is_full(self, max_participants):
        return len(self.participants) >= max_participants
    
    def change_location(self, new_location):
        self.event_location = new_location
        return self.event_location
    
    def event_details(self):
        participants_names = [participant.name for participant in self.participants]
        print(f"{self.event_name} - {self.event_date} - {self.event_location} - Participants: {', '.join(participants_names)}")
    
class Participant:
    def __init__(self, name, email, registration_time):
        self.name = name
        self.email = email
        self.registration_time = registration_time

    def register(self, event):
        event.add_participant(self)
        return f"{self.name} has registered for {event.event_name}."
    
    def deregister(self, event):
        event.remove_participant(self)
        return f"{self.name} has deregistered from {event.event_name}."
    
    def get_info(self):
        return f"Name: {self.name}, Email: {self.email}, Registration Time: {self.registration_time}"

event = Event("Music Concert", "2025-05-01", "Stadium")
participant1 = Participant("John Doe", "johndoe@example.com", "2025-04-01")
participant2 = Participant("Jane Smith", "janesmith@example.com", "2025-04-02")

print(participant1.register(event))
print(participant2.register(event))

event.event_details()

print(participant1.deregister(event))

event.event_details()