class shape:
    def area (self):
        return 0
    def describe (self):
        return f"I am a shape with area{self.area()}"
class circle(shape):
    def __init__(self,radius):
        self.radius = radius
    def area(self):
        return 3.14159 * self.radius ** 2

class rectangle(shape):
    def __init__(self,length,width):
        self.length = length
        self.width = length
    def area(self):
        return f"{int(self.length * self.width)}ft2"

class Triangle(shape):
    def __init__(self,height,base):
        self.height = height
        self.base = base
    def area(self):
        return f"{int((self.base * self.height) / 2 )} cm2"

c1 = Triangle(10,3)
print(c1.area())

c2 = rectangle(10,3)
print(c2.area())

class Animal:
    def info(self):
        return "This is animal "


class pet(Animal):
    def __init__(self,name,owner):
        self.name = name
        self.owner = owner

    def info(self):
        base = super().info()
        return f"{base} name {self.name} owner {self.owner} "


p1 = pet("dog","keshav")
print(p1.info())

