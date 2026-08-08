def multiplier(x):
    def inner(y):
        return x*y
    return inner
mul3=multiplier(3)
print(mul3(4))
print(mul3(5))