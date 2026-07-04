                                                                               #Q2. Write a function run_twice(func, value) that calls func on value twice and returns the
#final result.
def func(value):
    return value+5
def run_twice(func,value):
    return func(func(value))
print(run_twice(func,20))
