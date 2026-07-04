#Use functools.reduce() with a lambda to find the largest number from a given
#list Dynamically.
from functools import reduce
l=[1,20,908,45,67]
k=reduce(lambda x,y:x if x>y else y,l)
print(k)
