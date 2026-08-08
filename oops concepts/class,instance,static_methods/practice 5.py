# Q5. Create a class Temperature with:
# •	instance attribute celsius
# •	a static method to_fahrenheit(celsius)
# •	an instance method show_conversion() that uses the static method to print both values.
class Temperature:
    def __init__(self,c):
        self.c=c
    @staticmethod
    def to_fahreinheit(c):
        return (c*(9/5))+32
    def show_conversion(self):
        f=Temperature.to_fahreinheit(self.c)
        print(f"Celcius: {self.c}")
        print(f"fahreinheit:{f} ")
t1=Temperature(80)
t1.show_conversion()

