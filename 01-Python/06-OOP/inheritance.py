class Employee:
    def __init__(self, name):
        self.name = name

    def work(self):
        print(self.name, "is working")

class AndroidDeveloper(Employee):
    def develop_android_app(self):
        print(self.name, "is developing Android App")

developer = AndroidDeveloper("Priyal")
developer.work()  # Inherited method from Employee class
developer.develop_android_app()  # Specific method from AndroidDeveloper class