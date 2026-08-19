def numbers(n):
    for i in range(1,n+1):
        yield i
x=numbers(10)
for i in x:
    print(i)