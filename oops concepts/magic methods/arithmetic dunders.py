class Vector2D:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,o2):
        k=self.x+o2.x
        l=self.y+o2.y
        return f"({k},{l})"
    def __sub__(self,o2):
        k = self.x - o2.x
        l = self.y - o2.y
        return f"({k},{l})"
    def __mul__(self,o2):
        k = self.x * o2.x
        l = self.y * o2.y
        return f"({k},{l})"
    def __truediv__(self,o2):
        k = self.x / o2.x
        l = self.y / o2.y
        return f"({k},{l})"
    def __floordiv__(self,o2):
        k = self.x // o2.x
        l = self.y // o2.y
        return f"({k},{l})"
    def __mod__(self,o2):
        k = self.x % o2.x
        l = self.y % o2.y
        return f"({k},{l})"
    def __str__(self):
        return f"Vector2D{self.x,self.y}"
    def __repr__(self):
        return f"Vector2D({self.x},{self.y})"
v1=Vector2D(3,4)
v2=Vector2D(1,2)
print(v1+v2)
l=[v1,v2]
print(l)
