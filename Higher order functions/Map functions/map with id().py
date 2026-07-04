#8. Given a list of integers, use map() with id() to print the memory address
#of each element.
l=[10, 350, 10, 350, 20]
def memory(x):
    return id(x)
result=list(map(memory,l))
print(result)
