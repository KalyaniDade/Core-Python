def digit(s):
    for i in s:
        if i.isdigit():
            yield i
x=digit('kalyani@123')
for i in x:
    print(i)