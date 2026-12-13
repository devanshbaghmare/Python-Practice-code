class Circle:
    def __init__(self,radius):
        self.radius = radius #setter chalta hai 

    @property
    def radius(self): #getter
        return self._radius

    @radius.setter
    def radius(self,value): #setter
        if value <0:
            raise ValueError("Radius negative nahi ho skta")
        self._radius = value

circle = Circle(5)
print(circle.radius)#Getter chalta hai

circle.radius = 10 #setter chalta hai
print(circle.radius)#getter chalta hai ;output :10