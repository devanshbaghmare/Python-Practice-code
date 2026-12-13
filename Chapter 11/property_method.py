class Circle:
    def __init__(self, radius):
        self._radius = radius# _radius se value ander store hoti

    @property
    def radius(self):
        return self._radius# _radius se value bahar se read hoti hai 

circle = Circle(5)
print(circle.radius)


#seting value with @property

class Circle:
    def __init__(self,radius):
        self.radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self,value):
        if value < 0:
            raise ValueError("Radius negative nhi ho skta")
        self._radius = value

circle = Circle(5)
circle.radius = 10
print(circle.radius)