class Book:
    def  __init__(self,title,author,price):
        self.title=title
        self.author=author
        self.price=price
    def __str__(self):
        return f"{self.title} by {self.author} - Rs.{self.price}"
    def __repr__(self):
        return f"Book('{self.title}','{self.author}',{self.price})"
b1=Book("Richdad-Poordad","xxx",500)
print(b1)
print(repr(b1))