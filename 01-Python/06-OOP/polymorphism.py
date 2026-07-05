class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

class Bird(Animal):
    def sound(self):
        print("Bird tweets")

dog = Dog()
cat = Cat()
bird = Bird()
dog.sound()  # Output: Dog barks
cat.sound()  # Output: Cat meows
bird.sound()  # Output: Bird tweets

# Example usage
animals = [Dog(), Cat(), Bird()]

for animal in animals:
    print(animal.sound())  # Calls the overridden sound method for each animal