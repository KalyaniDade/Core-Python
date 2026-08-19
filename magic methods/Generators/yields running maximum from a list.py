def fun(l):
    h=float('-inf')
    for i in l:
        if i>h:
            h=i
        yield h
x=fun([3,1,4,2])
for i in x:
    print(i)

