class Teacher:
    def __init__(self, name, subject, experience_years, classroom,  is_available):
        self.name = name
        self.subject = subject
        self.experience_years = experience_years
        self.classroom = classroom
        self.students = []
        self.is_available = is_available
        self.attended_students = []
    def add_student(self, student):
        self.students.append(student)
        return self.students
    
    def remove_student(self, student):
        if student in self.students:
            self.students.remove(student)
            return self.students
        else:
            return "No students remove"
        
    def mark_attendance(self, student_name):
        if student_name in self.attended_students:
            return "Bu tələbə artıq qeyd olunub."
        elif student_name in self.students:
            self.attended_students.append(student_name)
            return f"{student_name} dərsə qeyd olundu."
        else:
            return "Bu tələbə müəllimin siyahısında yoxdur."

    def start_lesson(self):
        return f"{self.name} start is lesson"
    
    def end_lesson(self):
        return f"{self.name} end is lesson"
    
    def change_classroom(self, new_classroom):
        self.classroom = new_classroom
        return self.classroom
    
    def get_teacher_info(self):
        return f"Teacher name: {self.name}. Teacher subject: {self.subject}. Teacher experience years: {self.experience_years}. Teacher classroom: {self.classroom}. Teacher students: {self.students}. Teacher is_available: {self.is_available}"
    

teacher1 = Teacher(name="Eldar", subject="Math", experience_years=5, classroom="7A", is_available=True)

teacher1.add_student("Seymur")
teacher1.add_student("Kenan")
print(teacher1.mark_attendance("Seymur"))
print(teacher1.mark_attendance("Seymur"))
print(teacher1.mark_attendance("Orxan"))