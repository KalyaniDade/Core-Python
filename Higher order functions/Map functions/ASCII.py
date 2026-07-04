# def ascii(l):
#     for i in l:
#         return ord(i)
# l=["A","B,","C","D"]
# res=list(map(ascii,l))
# print(res)
#using map wth lambda
l=["A","B,","C","D"]
res=list(map(lambda i:ord(i),l))
print(res)