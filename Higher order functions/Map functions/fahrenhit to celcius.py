def celcius(f):
    return (f-32)*(5/9)
l=[160,650,890]
result=list(map(celcius,l))
print(result)
