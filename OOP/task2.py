class person:
    def __init__(self,name,email,password):
        self.name = name
        self._email = email
        self.__password = password
        
    def verify_password(self,guess,password):
        self.guess = guess
        self.__password = password
        if guess == password:
            print("you guess it ")

p1 = person("keshav","sanjok89@gmail.com","secret123")
guess = input("guess")
person.verify_password(guess)


