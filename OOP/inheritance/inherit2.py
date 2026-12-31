class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def role(self):
        return f"""Named::{self.name} 
            aged : {self.age}"""

class student(person):
    def role(self):
        base = super().role()
        return f"""
            {base} 
            Role:Student"""
class Teacher(person):
    def role(self):
        base = super().role()
        return f"""
        {base}
        role: Teacher
        """

S1 = student("sanjok","19")
T1 = Teacher("sanjok","19")

print(S1.role())
print(T1.role())

    