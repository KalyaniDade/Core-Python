# Q2. Design a class Product that:
# •	Maintains a base tax rate applicable to all products.
# •	Each product has a name and base price.
# •	Has a method to compute final price including tax.
# •	Can change tax rate for all products using one method.
# •	Includes a function to check whether a given price is valid or not (non-negative and realistic).
# Demonstrate:
# 1.	Creating multiple products.
# 2.	Changing the tax rate.
# 3.	Showing updated prices and validity checks.
class Product:
    tax_rate=20
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def final_price(self):
        if Product.is_valid(self.price):
            return self.price+((Product.tax_rate/100)*self.price)
        return "price must be greater than 0"
    @classmethod
    def change_tax(cls,new):
        cls.tax_rate=new
    @staticmethod
    def is_valid(price):
        return 0<=price<=100000
p1=Product("mobile",20000)
p2=Product("laptop",-1000)
print(p1.final_price())
print(p2.final_price())
Product.change_tax(50)
print(p1.tax_rate)
print(p2.tax_rate)
print(p1.final_price())
print(p2.final_price())
