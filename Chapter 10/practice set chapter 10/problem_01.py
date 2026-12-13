# create a class "programmer" for storing oinfo of few programmers working at microsoft
class Programmer:
    def __init__(self,name,salary):
        self.name = name 
        self.salary = salary

p = Programmer("Devansh",200000)
print(p.name,p.salary)
p2 = Programmer("Aniket",150000)
print(p2.name,p2.salary)