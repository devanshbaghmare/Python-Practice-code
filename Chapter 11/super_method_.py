class Animal:
    def __init__(self,name):
        self.name = name 

    def speak(self):
        print("Animal sound")

class Dog(Animal):
    def __init__(self,name,breed):
        super().__init__(name)#parent class ka init() call
        self.breed = breed

    def speak(self):
        super().speak()#parent class ka speak() call
        print("woof!")


doggy = Dog("Buddy","Labrador")
print(doggy.name)#Buddy
print(doggy.breed)#Labrador
doggy.speak()