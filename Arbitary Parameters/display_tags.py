def display_tags(**kwargs):
    print(kwargs)
    for i,j in kwargs.items():
        print(i,j)
display_tags(mangoes="2",apples="3",dogs="5")