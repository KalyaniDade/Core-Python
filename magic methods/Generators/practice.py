# def fun(x):
#     for i in range(1,x+1):
#         yield i
# x=fun(5)
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# def fun(n):
#     for i in range(n,0,-1):
#         yield i
# x=fun(5)
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# def even(n):
#     i=1
#     while i<=n:
#         yield i*2
#         i=i+1
# x=even(10)
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
#
# def even(l):
#     for i in l:
#         if i%2==0:
#             yield i
# x=even([1,2,3,4,5])
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# def positive(l):
#     for i in l:
#         if i>0:
#             yield i
# x=positive([1, -2, 0, 5, -7, 10, -1, 20])
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# def characters(s):
#     for i in s:
#         yield i
# g = characters("kalyani")
# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))
def reverse(s):
    c=len(s)-1
    while c>=0:
        yield s[c]
        c=c-1
g=reverse("kalyani")
for i in g:
    print(i)



