def dec(func):
    def inner():
        print("Before Function")
        func()
        print("After Function")

    return inner
@dec
def greet():
    print("Hello")
greet()