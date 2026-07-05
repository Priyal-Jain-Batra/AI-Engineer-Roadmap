class Student:
    def __init__(self, student_id, name, course):
        self.student_id = student_id
        self.name = name
        self.course = course

    def display(self):
        print("\nStudent Details:")
        print("----------------")
        print(f"ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Course: {self.course}")

student1 = Student(101, "Priyal", "AI Engineering")
student1.display()