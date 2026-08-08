def max_limit(n):
    def dec(func):
        def inner(*p):
            result = func(*p)
            if result > n:
                print("Limit Exceeded")
                return None
            return result
        return inner
    return dec
@max_limit(100)
def fun(a):
    return a * a
print(fun(2))
fun(11)

