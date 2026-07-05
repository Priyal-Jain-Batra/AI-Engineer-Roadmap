class Employee:
    def work(self):
        print("Employee is working")

class AndroidDeveloper(Employee):
    def work(self):
        print("Android Developer is writing Kotlin code")

developer = AndroidDeveloper()
developer.work()  # Calls the overridden method in AndroidDeveloper class