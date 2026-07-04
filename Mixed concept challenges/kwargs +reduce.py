#Q7.  **kwargs + reduce(): Write a function weighted_average(**scores) where keys are
# subjects and values are scores. Use reduce() to compute the average of all values.
from functools import reduce
def weighted_average(s=0,c=0,**scores):
    for i in scores.values():
        s=s+i
        c=c+1
    return s/c
print(weighted_average(maths=89,science=67,social=87,telugu=78))

