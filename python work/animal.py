class animals:
    def speak(self):
        print("Animal speaks")

class Dog(animals):
    def speak(self):
        print("Dog barks 🐶")

dog = Dog()
dog.speak()        