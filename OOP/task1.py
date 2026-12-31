class Employee:
    company = "Techcorp"
    employee_count = 0

    def __init__(self,name,role):
        self.name = name
        self.role = role
        Employee.employee_count += 1

Employ1 = Employee("swarnim","hacker")
Employ2 = Employee("pranish","SOC l1 ")
Employ3 = Employee("keshav","CISO")
Employ4 = Employee("sanjok","CTO")


print(Employee.employee_count)


        