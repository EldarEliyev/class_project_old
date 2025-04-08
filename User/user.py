from datetime import datetime

class User:
    def __init__(self, first_name, last_name, email, phone_number, birth_date, password, account):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone_number = phone_number
        self.birth_date = datetime.strptime(birth_date, "%Y-%m-%d")
        self.password = password
        self.address = []
        self.account = account

    def update_info(self, new_email, new_phone_number):
        self.email = new_email
        self.phone_number = new_phone_number
        print(self.email)
        print(self.phone_number)

    def get_full_name(self):
        return f"firstname: {self.first_name}. lastname: {self.last_name}"
    
    def is_adult(self):
        today = datetime.today()
        age = today.year - self.birth_date.year - ((today.month, today.day) < (self.birth_date.month, self.birth_date.day))
        return age >=18
    
    def change_password(self, current_password, new_password):
        if self.password == current_password:
            self.password = new_password
            return self.password
        else:
            return "Incorrect current password"
        
    def get_user_info(self):
       return f"First Name: {self.first_name}. Lastname : {self.last_name}. Email : {self.email}. Phone Number: {self.phone_number}. Birth date: {self.birth_date.date()} "
    
    def add_address(self, address):
        self.address.append(address)
        return self.address
    
    def remove_address(self, address):
        if address in self.address:
            self.address.remove(address)
            return self.address
        else:
            return "No address remove"
        
    def get_addresses(self):
        return self.address
    
    def deactivate_account(self):
        self.account = False
        return f"Account deactivated: {self.account}"
    
user1 = User(first_name="John", last_name="Doe", email="johndoe@example.com", phone_number="123456789", birth_date="2000-05-15", password="password123", account=True)


user1.update_info("john.doe@newmail.com", "987654321")

print(user1.get_full_name())

print(user1.is_adult())

print(user1.change_password("password123", "newpassword456"))

print(user1.get_user_info())

user1.add_address("123 Main St, New York")
print(user1.get_addresses())

user1.remove_address("123 Main St, New York")
print(user1.get_addresses())

print(user1.deactivate_account())