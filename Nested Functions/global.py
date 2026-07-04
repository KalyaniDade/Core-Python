a=30
def fun():
    global a
    a=700
    print(a)
print(a)
fun()
print(a)