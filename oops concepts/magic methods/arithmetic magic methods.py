class Vector:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,o2):
        k=self.x+o2.x
        l=self.y+o2.y
        return f"({k},{l})"
    def __sub__(self,o2):
        k=self.x-o2.x
        l=self.y-o2.y
        return f"({k},{l})"
    def __str__(self):
        return f"Vector({self.x},{self.y})"# if thre are more objects then we just creater and return vector object
    def __repr__(self):
        return f"({self.x},{self.y})"
v1=Vector(7,8)
v2=Vector(6,7)
print(v1+v2)
print(v1-v2)
print(v1)
print(v2)
l=[v1,v2]
print(l)