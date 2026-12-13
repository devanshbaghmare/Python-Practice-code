class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("dog is barking")

class Cat(Animal):
    def meow(self):
        print("Cat is meow")

d = Cat()
c = Dog()
d.eat()
c.bark()
d.meow()
