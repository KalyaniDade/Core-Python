def validate_positive(func):
    def inner(*args):
        for i in args:
            if i<0:
                print("Error")
                return None
        return func(*args)
    return inner
@validate_positive
def fun(a,b):
    print(a*b)
fun(10,20)
