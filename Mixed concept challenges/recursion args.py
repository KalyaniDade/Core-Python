# Q2. *args + RECURSION: Write a recursive function that takes *args of numbers and
# returns their sum WITHOUT using the built-in sum().
def rec(*args,s=0):
    if len(args)==0:
        return 0
    return args[0]+rec(*args[1:])
print(rec(10,20,30,40,50))


