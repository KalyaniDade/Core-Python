
def call_limit(n):
    def dec(func):
        c=0
        def inner():
            nonlocal c
            if c>=n:
                print("Call Limit Exceeded")
                return
            c=c+1
            func()
        return inner
    return dec

@call_limit(3)
def hello():
    print("Hello")
hello()
hello()
hello()
hello()
hello()