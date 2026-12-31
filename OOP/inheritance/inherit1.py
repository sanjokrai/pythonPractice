## Task 1
class shape:
    def info (self):
        print("I am a shape")

class square(shape):

    def info(self):
        print("I am square")

class Circle(shape):
    def info(slef):
        print("I am Circle")

ob1 = Circle()
print(ob1.info())


## Task 2

class Vehicle:
    def fuel_type(self):
        print("Unknown")

class ElectricCar(Vehicle):
    def fuel_type(self):
        return "Electric "
class GasCar (Vehicle):
    def fuel_type(self):
        return"Gasoline"
car1 = ElectricCar()
print(car1.fuel_type())


## task 3
class Person:
    def greet(self):
        return "Keshav"
class Formalperson(Person):
    def greet(self):
        newgreet = super().greet()
        return f"{newgreet} pleased to meet you"

p1 = Formalperson()
print(p1.greet())