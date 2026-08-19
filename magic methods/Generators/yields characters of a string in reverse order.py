def reverse(s):
    c=len(s)-1
    while c>=0:
        yield s[c]
        c=c-1
g=reverse("kalyani")
for i in g:
    print(i)