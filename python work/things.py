# class
class car :
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color

    def drive(self):
        print(f"{self.color} {self.brand} is driving 🚗")

#object
car1 = car("BMW","Black")
car2 = car("tesla","white")

car1.drive()
car2.drive()