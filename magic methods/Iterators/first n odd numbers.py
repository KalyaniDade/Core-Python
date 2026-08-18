class Odd:
    def __init__(self,n):
        self.n=n
        self.count=0
        self.current=1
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
o1=Odd(5)
for i in o1:
    print(i)