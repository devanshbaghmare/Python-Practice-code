class Factory:
    def __init__(self,materials,zips):
        self.materials = materials
        self.zips = zips

class Bhopalfactory(Factory):
    def __init__(self, materials, zips,colors):
        super().__init__(materials, zips)
        self.color = colors

class madrasfactory(Bhopalfactory):
    def __init__(self, materials, zips, color,pockets):
        super().__init__(materials, zips, color)
        self.pocket = pockets

obj = madrasfactory("coton",10,"black",4)
print(obj.materials)
print(obj.zips)
print(obj.color)
print(obj.pocket)
