class Car:
    fuel_type="Petrol"
    def __init__(self,make,model,year,price):
        self.make=make
        self.model=model
        self.year=year
        self.price=price
c1=Car("Hundai","nexon",2025,100000)
c2=Car("tata","creta",2026,700000)
print(c1.__dict__)
print(c2.__dict__)
print(Car.fuel_type)