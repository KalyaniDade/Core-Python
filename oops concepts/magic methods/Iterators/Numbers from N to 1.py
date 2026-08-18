# 2.	Create an custom iterator that prints numbers from N to 1.
class Custom:
    def __init__(self,n):
        self.n=n
        self.current=n
    def __iter__(self):
        return self
    def __next__(self):
        if self.current<1:
            raise StopIteration
        else:
            v=self.current
            self.current-=1
            return v
c1=Custom(10)
for i in c1:
    print(i)