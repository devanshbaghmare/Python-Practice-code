class Student:
    def __init__(self,name,rollnum,marks):
       #instance attrbutes
        self.name = name
        self.rollnum = rollnum
        self.marks = marks

s1 = Student("Devansh",101,90)

print(s1.name)
print(s1.rollnum)
print(s1.marks)

s1.marks =88

print(s1.marks)
