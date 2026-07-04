#Use reduce() to find the longest string in a list: ['cat', 'elephant', 'dog', 'rhinoceros']
from functools import reduce
l=['cat', 'elephant', 'dog', 'rhinoceros']
k=reduce(lambda x,y:x if len(x)>len(y) else y,l)
print(k)