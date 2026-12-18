# Name: Juhi Kumari
# Roll No: RU-25-10629
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department, self.calculate_salary())


class FullTimeEmployee(Employee):
    def calculate_salary(self):
        hra = 6000
        da = 3000
        bonus = 2000
        return self.base_salary + hra + da + bonus


class PartTimeEmployee(Employee):
    def calculate_salary(self):
        hours = 80
        return self.base_salary * hours   #


class Intern(Employee):
    def calculate_salary(self):
        attendance = 0.9   
        return self.base_salary * attendance


employees = [
    FullTimeEmployee(1, "Riya", "IT", 30000),
    PartTimeEmployee(2, "Aman", "HR", 200),
    Intern(3, "Neha", "Sales", 10000)
]

total = 0
for e in employees:
    e.display_info()
    total = total + e.calculate_salary()

print("Total:", total)