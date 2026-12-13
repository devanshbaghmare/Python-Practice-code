class Student:
    school = "govt.  school"#class attribute
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

s1 = Student("Dev",90)
print(s1.name)
print(s1.marks)
print(s1.school)