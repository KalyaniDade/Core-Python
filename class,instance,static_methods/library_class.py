class Book:
    name="Central Library"
    def __init__(self,title,authr,toc,ac):
        self.title=title
        self.authr=authr
        self.toc=toc
        self.ac=ac
    def borrow_book(self):
        if self.ac==0:
            print("Book Not Available")
        else:
            self.ac -= 1
    def return_book(self):
        self.ac+=1
    def display_status(self):
        print(f"Name of library {Book.name}")
        print(f"titlt:{self.title}")
        print("Author name:",self.authr)
        print("Total num of copies:",self.toc)
        print("Available Copies:",self.ac)
    @classmethod
    def change(cls,new):
        cls.name=new
b1=Book("rich dad","rao",50,20)
b2=Book("Poor dad","Keer",60,30)
b1.display_status()
b2.display_status()
b1.borrow_book()
b1.borrow_book()
b1.display_status()
b1.return_book()
b1.display_status()
b2.display_status()
b1.change("City Library")
b1.display_status()
b2.display_status()
