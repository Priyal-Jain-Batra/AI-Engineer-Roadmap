class Employee:
    def __init__(self, name):
        self.name = name

class AndroidDeveloper(Employee):
    def __init__(self, name, language):
        super().__init__(name)
        self.language = language

    def display(self):
        print(self.name, "is an Android Developer proficient in", self.language)

developer = AndroidDeveloper("Priyal", "Kotlin")
developer.display()  # Calls the display method in AndroidDeveloper class