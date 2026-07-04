def multiply_all(*args):
    product=1
    for i in args:
        product=product*i
    return product
res=multiply_all(10,2,3)
print(res)