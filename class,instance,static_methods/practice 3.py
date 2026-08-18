# Q3. Create a class MathOps with a static method is_even(num) that returns True if the number is even.
# Then call it both from the class and an instance.
class MathOps:
    @staticmethod
    def is_even(n):
        if n%2==0:
            return True
        return False
m1=MathOps()
print(MathOps.is_even(3))
print(m1.is_even(100))

