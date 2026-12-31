from abc import ABC,abstractmethod


class Employee:
    def __init__(self,name):
        self.name =name 

    @abstractmethod
    def calculate_salary(self):
        pass

    def display_info(self):
        return f"{self.name} an employee of lala company"


class Fulltime(Employee):
    def calculate_salary(self):
        return "Full time Employee salary is 10 core"

class Parttime(Employee):
    def calculate_salary(self):
        return "part time salary is 100 core"


E1 = Fulltime("keshav")
print(E1.calculate_salary())
print(E1.display_info())


