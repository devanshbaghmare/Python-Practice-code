class Animal:
    def eat(self):
        print("animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

a = Dog()
a.eat()
a.bark()