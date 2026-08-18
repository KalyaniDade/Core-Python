# # Q4. Create a class Car with:
# # •	instance attribute mileage
# # •	class attribute wheels = 4
# # Add an instance method display_specs() that prints mileage and wheels.
# # Then change wheels using a class method, and print again.
class Car:
    wheels=4
    def __init__(self,milage):
        self.milage=milage
    def display_specs(self):
        print(f"Milage: {self.milage}")
        print(f"Wheels: {self.wheels}")
    @classmethod
    def change(cls,new):
        cls.wheels=new
        print(f"New wheels={cls.wheels}")
c1=Car(15)
c2=Car(20)
c1.display_specs()
c2.display_specs()
Car.change(8)
c1.display_specs()
c2.display_specs()
