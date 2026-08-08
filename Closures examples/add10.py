
def adder(x):
    def inner(y):
        return x+y
    return inner
add10=adder(10)
print(add10(5))
print(add10(8))