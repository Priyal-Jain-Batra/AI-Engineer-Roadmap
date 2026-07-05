class Engine:
    def start(self):
        print("Engine started")

    def stop(self):
        print("Engine stopped")

class Car:
    def __init__(self):
        self.engine = Engine()  # Composition: Car has an Engine

    def start(self):
        self.engine.start()  # Delegating the start method to Engine

    def stop(self):
        self.engine.stop()  # Delegating the stop method to Engine

    def drive(self):
        self.engine.start
        print("Car is Moving")

car = Car()
car.start()  # Calls the start method of Engine through Car
car.drive()  # Calls the drive method of Car, which uses Engine