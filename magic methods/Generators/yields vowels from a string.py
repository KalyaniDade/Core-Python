def fun(s):
    for i in s:
        if i in "aeiouAEIOU":
            yield i
x=fun("kalyani")
for i in x:
    print(i)