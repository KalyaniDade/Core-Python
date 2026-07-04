# def fun():
#     x=300
#     def fun2():
#         nonlocal x
#         def fun3():
#             nonlocal x
#             x=200
#             print(x)
#         fun3()
#     print(x)
#     fun2()
#     print(x)
# fun()
# n=-1
# if n==0:
#     print("invalid input")
# else:
#     n=abs(n)
#     c=0
#     for i in range(1,n+1):
#         if n%i==0:
#             fc=0
#             for j in range(1,i+1):
#                 if i%j==0:
#                     fc=fc+1
#
#             if fc==2 and i>1:
#                 print(i,end=" ")
#                 c=c+1
#     if c==0:
#         print("No Numbers")






