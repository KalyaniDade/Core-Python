def check_even(func):
    def inner(*args):
        for i in args:
            if i%2==1:
                print("Only even numbers are allowed")
                return None
        return func(*args)
    return inner
@check_even
def add(*args):
    print(sum(args))
add(2, 4, 6, 8)
add(2,4,8,9)