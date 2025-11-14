class Animal:
    def speak(self):
        print("Animal make different sound ")
class Dog(Animal):
    def speak(self):
        print("dog barks")
class cat(Animal):
    def speak(self):
        print("cat Meows")
for pet in (Dog(),cat()):
    pet.speak()