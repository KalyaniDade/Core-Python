def power(x:int)->int:
    def inner(y:int)->int:
        return y**x
    return inner
square=power(2)
cube=power(3)
print(square(5))
print(cube(4))