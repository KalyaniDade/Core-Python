# Q6. Create a class Book with:
# •	instance attributes title, author
# •	a class variable total_books
# •	a class method from_string(cls, book_str) that creates an object from "title-author" format
# •	a static method is_valid_title(title) that checks if title has at least 3 characters
# •	increment total_books for every book created
class Book:
    total_books=0
    def __init__(self,title,author):
        self.title=title
        self.author=author
        Book.total_books+=1
    @classmethod
    def from_string(cls,book_str):
        title,author=book_str.split("-")
        if cls.is_valid_title(title):
            return cls(title,author)
        else:
            print("Invalid title")
            return None
    @staticmethod
    def is_valid_title(title):
        return len(title)>=3
b1=Book.from_string("Rich-dad")
b2=Book.from_string("pr-dad")
if b1:
    print(b1.title)
else:
    print("nothing in the object")
if b2:
    print(b2.title)
else:
    print("Nothing in the object")
print(Book.total_books)
