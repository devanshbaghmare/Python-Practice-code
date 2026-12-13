class Dog:
    def speak(self):
        print("woof!")
class cat:
    def speak(self):
        print("meow!")
class peacock:
    def speak(self):
        print("kooon!")

animals = [Dog(),cat(),peacock()]

for animal in animals:
    animal.speak()