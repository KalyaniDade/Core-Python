def dec(func):
    def inner(a,b):
        func(a,b)
    return inner
@dec
def adding(x,y):
    print(x+y)
adding(12,12)