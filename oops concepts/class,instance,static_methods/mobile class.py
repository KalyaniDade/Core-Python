class Mobile:
    brand="Samsung"
    def __init__(self,model,price,storage):
        self.model=model
        self.price=price
        self.storage=storage
    def discount(self,amount):
        self.price-=amount
    def display(self):
        print(f"Brand: {Mobile.brand}")
        print(f"Model: {self.model}")
        print(f"Model: {self.price}")
        print(f"Storage: {self.storage}")
    @classmethod
    def change(cls,new_brand):
        cls.brand=new_brand
m1=Mobile("S24",80000,"256GB")
m2=Mobile("A55",40000,"128GB")
m1.display()
m1.discount(5000)
m1.display()
m2.display()
Mobile.change("Apple")
m1.display()
m2.display()