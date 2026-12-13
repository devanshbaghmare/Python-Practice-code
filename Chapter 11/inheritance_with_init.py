class person:
    def __init__(self,name):
        self.name = name

    def show_name(self):
        print("Name :",self.name)

class student(person):
    def __init__(self,name,marks):
        super().__init__(name)