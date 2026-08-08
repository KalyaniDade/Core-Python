class Book:
    total_books=0
    def __init__(self,n,a):
        self.name=n
        self.author=a
    @classmethod
    def creation(cls,n,a):
        if len(n)<5:
            print("title is too short")
            return None

        return cls(n,a)

    @classmethod
    def update(cls,nt):
        cls.total_books=nt
        print("Total books: ",cls.total_books)
b1=Book.creation("opoii","author")
if b1 is not None:
    b1.update(30)







