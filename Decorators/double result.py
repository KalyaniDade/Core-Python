def double_result(func):
    def inner(*args):
        return func(*args)*2
    return inner
@double_result
def add(a, b):
    return a + b
print(add(10, 20))


