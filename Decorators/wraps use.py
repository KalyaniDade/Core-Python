import functools
def dec(func):
    @functools.wraps(func)
    def inner(x, y):
        return func(x, y)
    return inner
@dec
def add(a, b):
    return a + b
print(add(10, 20))
print(add.__name__)

