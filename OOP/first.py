class Book :
    title = "Goodwill"
    author = "frankkafka"
    pages = 500

book1 =Book()
print(book1.title)

class Movie :
    title = "doomsday"
    director = "stan lee"
    year = 2026

movie1 = Movie()
print(movie1.title)

class phoneContact :
    name = "sanjok"
    number = "98234132423"
    email = "sanjokpuma67@gmail.com"


cont1 = phoneContact()
cont1.name = "tony"
print(cont1.email)
print(cont1.name)

class animal :
    eyes=2
    mouth=1
    leg=4

    def makingsound(self,type):
        self.type = type
        print(f"{self.name} is making {self.type}")

ani1 = animal()
ani1.name = "max"
ani1.makingsound("bark")

ani2 = animal()
ani2.name = "tommy"
ani2.makingsound("meow")




class greeter:
    def __init__(self,name,age):
        self.name = name
        self.age = age


    def greet(self,team="Avenger"):
        self.team=team
        print(f"welcome {self.name} of Team {self.team}")

name = input("Enter your name ")
mem1 = greeter(name,2)
print(mem1.greet())

