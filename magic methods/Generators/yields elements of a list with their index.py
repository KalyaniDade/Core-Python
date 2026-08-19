def fun(l):
    for i in range(len(l)):
        yield l[i]
x=fun([1,2,3,4,5])
for i in x:
    print(i)
