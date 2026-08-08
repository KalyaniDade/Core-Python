def discount(x):
    def inner(y):
        return int(y-(x/100)*y)
    return inner
discount20=discount(20)
print(discount20(1000))
print(discount20(500))