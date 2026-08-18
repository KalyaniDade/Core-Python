# Q9. Design a LibraryMember class that:
# •	Tracks total active members.
# •	Each member has a name and books_borrowed count.
# •	Has a function to borrow books, with borrowing limit common to all.
# •	Allows updating borrowing limit globally.
# •	Has a static function to check if book title is valid (non-empty string, reasonable length).
# Demonstrate:
# 1.	Borrowing books for multiple users.
# 2.	Changing borrowing limits.
# 3.	Validating book titles before borrowing.
class LibraryMember:
    total_active_members=0
    borrow_limit=5
    def __init__(self,name,books_borrowed):
        self.name=name
        self.books_borrowed=books_borrowed
        LibraryMember.total_active_members+=1
    def borrow(self,title,qty):
        if self.valid(title):
            if self.books_borrowed+qty >= LibraryMember.borrow_limit:
                return "Borrow limit reached"
            self.books_borrowed += 1
            return f"{self.name} borrowed '{title}'. Total books: {self.books_borrowed}"
        return f"invalid title"
    @classmethod
    def update(cls,new):
        cls.borrow_limit=new
    @staticmethod
    def valid(title):
        return len(title)>=8
b1=LibraryMember("x",3)
b2=LibraryMember("y",4)
LibraryMember.update(6)
print(b1.borrow("Pythonprogramming",1))
print(b2.borrow("rich",7))
print(LibraryMember.total_active_members)


