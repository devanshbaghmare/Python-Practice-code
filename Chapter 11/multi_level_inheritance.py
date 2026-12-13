class Animal:
    def eat(self):
        print("animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

class Puppy(Dog):
    def play(self):
        print("Puppy is playing")

d = Puppy()
d.eat()
d.bark()
d.play()