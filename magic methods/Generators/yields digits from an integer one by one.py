def fun(n):
    n=str(n)
    for i in n:
        yield i
x=fun(12345)
for i in x:
    print(i)
