class Inventory:
    total_items=0
    min_stock_threshold=20
    def __init__(self):
        self.stock={}
    def add(self,item,qty):
        if Inventory.valid(qty):
            self.stock[item]=qty
            Inventory.total_items+=qty
            print(f"{item} added successfully")
            self.display()
        else:
            print("Quantity is below minimum threshold")
    def remove(self,item):
        if item in self.stock:
            Inventory.total_items -= self.stock[item]
            self.stock.pop(item)
            print(f"{item} removed successfully")
            self.display()
        else:
            print(f"{item} not found.")
    @classmethod
    def update(cls, new):
        cls.min_stock_threshold = new
    @staticmethod
    def valid(qty):
        return qty>=Inventory.min_stock_threshold
    def display(self):
        print("\nItem : Quantity")
        for item,qty in self.stock.items():
            print(f"{item} : {qty}")
        print("Minimum Threshold:",Inventory.min_stock_threshold)
        print("Total Items:",Inventory.total_items)
i1=Inventory()
i2=Inventory()
i1.add("Book", 60)
i1.add("Pen", 90)
i2.add("Pencil", 50)
Inventory.update(40)
i2.add("Eraser", 30)     # Invalid
i2.add("Scale", 45)      # Valid
i1.remove("Book")






