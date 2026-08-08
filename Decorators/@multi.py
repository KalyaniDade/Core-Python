def dec(fun):
    def inner(a,b):
        fun(a,b)
    return inner
@dec
def multi(x,y):
    print(x*y)
k=dec(multi)
k(10,20)