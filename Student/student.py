class Student:
    def __init__(self, name, age, grade_level, student_id, subjects:list, attendance, assignments, gpa, is_graduated):
        self.name = name
        self.age = age
        self.grade_level = grade_level
        self.student_id = student_id
        self.subjects = subjects
        self.attendance = attendance
        self.assignments = assignments
        self.gpa = gpa
        self.is_graduated = is_graduated

    def add_subject(self, subject):
        self.subjects.append(subject)
        return self.subjects
    
    def submit_assignment(self, subject, status):
        self.assignments[subject] = status
        return self.assignments
    
    def update_attendance(self, percent):
        self.attendance = percent
        return self.attendance
    
    def calculate_gpa(self):
        return self.gpa
    
    def graduate(self):
        self.is_graduated = True
        return self.is_graduated
    
    def get_profile(self):
        return f"Student name: {self.name}. Student age: {self.age}. Student grade"
    
    def remove_subject(self, subject):
        if subject in self.subjects:
            self.subjects.remove(subject)
            return self.subjects
        else:
            return "No subject found"
        
    def update_grade_level(self, new_level):
        self.grade_level = new_level
        return self.grade_level
    

student = Student("John", 12, "9th", "12345", ["Math", "Science"], 80, {"Math": "Submitted", "Science": "Submitted"}, 4.0, False)

print(student.add_subject("English"))
print(student.submit_assignment("English", "Submitted"))
print(student.update_attendance(90))
print(student.calculate_gpa())
print(student.graduate())
print(student.get_profile())
print(student.remove_subject("English"))
print(student.update_grade_level("10th"))
