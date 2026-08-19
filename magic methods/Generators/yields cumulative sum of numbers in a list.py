def fun(l):
    s=0
    for i in l:
        s=s+i
        yield s
x=fun([1,2,3])
for i in x:
    print(i)
