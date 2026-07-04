#Use reduce() to find the product of all numbers in a list: [1, 2, 3, 4, 5] → 120
from functools import reduce
l=[1,2,3,4,5]
k=reduce(lambda x,y:x*y,l)
print(k)