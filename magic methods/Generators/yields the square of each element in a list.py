def square(l):
    for i in l:
        yield i*i
x=square([2,3,4,5])
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
for i in x:
    print(i)