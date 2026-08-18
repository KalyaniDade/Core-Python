class Custom:
    def __init__(self,n):
        self.n=n
        self.current=1
    def __iter__(self):
        return self
    def __next__(self):
        if self.current>self.n:
            raise StopIteration
        else:
            v=self.current
            self.current+=1
            return v
c1=Custom(10)
for i in c1:
    print(i)