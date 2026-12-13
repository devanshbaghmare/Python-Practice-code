class Dog :
    species = "Canis Familiaris"#class variable

    def __init__(self,name):
        self.name = name

    @classmethod
    def get_species(cls):
        return cls.species


print(Dog.get_species())# call from name of class

#@classmethod constructor bannae ke liye bhi kam aata hai
class Dog:
    def __init__(self,name,breed):
        self.name = name
        self.breed = breed 

    @classmethod
    def from_string(cls,info):
        name,breed = info.split(",")
        return cls(name,breed)

doggy = Dog.from_string("Buddy,Labrador")
print(doggy.name)
print(doggy.breed)