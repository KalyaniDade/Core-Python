# 3.	Create an custom iterator that prints the first N even numbers.
class Even:
    def __init__(self,n):
        self.n=n
        self.current=0
        self.count=0
    def __iter__(self):
        return self
    def __next__(self):
        if self.count>=self.n:
            raise StopIteration
        else:
            v=self.current
            self.current+=2
            self.count+=1
            return v
e1=Even(4)
for i in e1:
    print(i)