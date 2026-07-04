def fun():
    x=700
    def fun2():
        nonlocal x
        x=200;y=300
        print(x,y)
    print(x)#700
    fun2()# 200 300
    print(x)#200
fun()
