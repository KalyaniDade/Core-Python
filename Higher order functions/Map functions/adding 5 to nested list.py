#1. Use map() with a lambda to add 5 to every element of the following nested
# l=[[1, 2], [3, 4], [5, 6]]
# add=list(map(lambda nestedlist:list(map(lambda x:x+5,nestedlist)),l))
# print(add)

l=[[1, 2], [3, 4], [5, 6]]
l1=[5]
add=list(map(lambda x:x+l1,l))
print(add)

