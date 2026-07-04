# Sort a list of tuples (name, age) by age in descending order using sorted() with a
# lambda key.
l=[("kalyani",22),("Mithra",20),("Kavya",28)]
k=sorted(l,key=lambda x:x[1],reverse=True)
print(k)