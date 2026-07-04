# 2. Given two lists:
# a = [1, 2, 3, 4] b = [10, 20, 30, 40]
# Use map() with a lambda to create a new list containing the sum of corresponding
# elements.
# What happens if the lists are of unequal length?
a = [1, 2, 3, 4,5,6]
b = [10, 20, 30, 40,50]
result=list(map(lambda a,b:a+b,a,b))
print(result)
#if the lists are of unequal lengths the also only upto corresponding elements it will add remaining it will not consider

