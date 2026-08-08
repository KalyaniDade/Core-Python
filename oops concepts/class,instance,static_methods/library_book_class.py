class LibraryBook:
    library_name="Central Library"
    def __init__(self,book_name,author,price,copies):
        self.book_name=book_name
        self.author=author
        self.price=price
        self.copies=copies
    def borrow(self,n):
        print(f"Copies before : {self.copies}")
        print(f"Borrowed : {n}")
        self.copies = self.copies - n
        print(f"Copies after : {self.copies}")
    def add_books(self,n):
        print("Added :",n)
        self.copies=self.copies+n
        print(f"Available Copies : {self.copies}")
    def display(self):
        print("Library Name :",self.library_name)
        print("Book Name :",self.book_name)
        print("Author:",self.author)
        print("Available Copies: ",self.copies)
b1=LibraryBook("Python","Guido",500,10)
b2=LibraryBook("Java","James",600,8)
b1.display()
b1.borrow(2)
b1.display()
b1.add_books(5)
b1.display()
print(LibraryBook.library_name)
print(b1.library_name)
print(b2.library_name)
print(b1.__dict__)
print(b2.__dict__)