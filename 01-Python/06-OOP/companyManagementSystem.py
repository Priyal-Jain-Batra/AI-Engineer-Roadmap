class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("\nPerson Details:")
        print("----------------")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

# person1 = Person("Priyal", 35)
# person1.display()

class Employee(Person):
    def __init__(self, name, age, employee_id, salary):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.salary = salary

    def display(self):
        super().display()
        print(f"Employee ID: {self.employee_id}")
        print(f"Salary: {self.salary}")

# employee1 = Employee("Priyal", 35, "121", 4000000)
# employee1.display()

class AndroidDeveloper(Employee):
    def __init__(self, name, age, employee_id, salary, programming_language):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print(f"Language: {self.programming_language}")

# developer1 = AndroidDeveloper("Priyal", 35, "121", 4000000, "Kotlin")
# developer1.display()

class AIEngineer(AndroidDeveloper):
    def __init__(self, name, age, employee_id, salary, programming_language, ai_specialization):
        super().__init__(name, age, employee_id, salary, programming_language)
        self.ai_specialization = ai_specialization

    def display(self):
        super().display()
        print(f"LLM: {self.ai_specialization}")

ai_engineer1 = AIEngineer("Priyal", 35, "121", 4000000, "Kotlin", "GPT-5.5")
ai_engineer1.display()