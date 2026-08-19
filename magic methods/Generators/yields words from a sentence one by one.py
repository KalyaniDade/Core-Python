def fun(s):
    for i in s.split():
        yield i
x=fun("Python is a easy language")
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))