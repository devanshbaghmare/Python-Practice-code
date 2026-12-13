class Employee:
    def calculate_salary(self):
        print("basic sallary calculation")

class Developer(Employee):
    def calculate_salary(self):
        super().calculate_salary()
        print("Developer salary calclation")

e = Developer()
e.calculate_salary()