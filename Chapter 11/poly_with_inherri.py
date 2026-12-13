class Animal:
    def speak(self):
        print("Animal makes a sound")

class Dog(Animal):
    def speak(self):
        print("woof!")
    
class Cat(Animal):
    def speak(self):
        print("woof!")

animals=[Dog(),Cat(),Animal()]

for animal in animals:
    animal.speak()
