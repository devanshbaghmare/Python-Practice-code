class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(self.name,self.marks)

students=[
    Student("Dev",88),
    Student("Krishna",87),
    Student("Ram",86)
]

for student in students:
    student.display()