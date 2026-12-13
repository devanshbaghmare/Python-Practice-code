#Class
class Student:  
    def __init__(self, naam, age, class_name):
        self.naam = naam
        self.age = age
        self.class_name = class_name

    def introduce(self):
        print("Main", self.naam, "hoon,", self.class_name, "me padhta hoon.")

#Objects
s1 = Student("devansh",19,"Cse") 
s2 = Student("rahul",19,"Cse")
print(s1.naam)
print(s1.age)
print(s1.class_name)
print(s2.naam)
print(s2.age)
print(s2.class_name)