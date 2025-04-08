from faker import Faker

fake = Faker('az.Az')
class Manager:
    def __init__(self, name, department,  salary, is_active):
        self.name = name
        self.department = department
        self.employees = []
        self.salary = salary
        self.is_active = is_active

    def add_employee(self):
        self.employees.append(fake.first_name())
        return self.employees
    
    def remove_employee(self, employee):
        if employee in self.employees:
            return self.employees.remove(employee)
        else:
            return "No employees remove"
    
    def update_salary(self, new_salary):
        self.salary = new_salary
        return self.salary
    
    def get_info(self):
        return f"Manager name: {self.name}. Manage department: {self.department}. Manager employees: {self.employees}. Manager salary: {self.salary}. Manager is active : {self.is_active}"
    
    def list_employees(self):
        return self.employees
    

manager = Manager(name=fake.name(), department="HR", salary=4500, is_active=True)

print(manager.get_info())
print(manager.add_employee())
print(manager.add_employee())
print(manager.list_employees())
print(manager.update_salary(5000))
print(manager.remove_employee(manager.employees[0]))
print(manager.list_employees())