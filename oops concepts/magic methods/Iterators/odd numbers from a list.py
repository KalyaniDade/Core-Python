class OddList:
    def __init__(self,l):
        self.l=l
        self.current=0
    def __iter__(self):
        return self
    def __next__(self):
        while self.current<len(self.l):
            v=self.current
            self.current+=1
            if self.l[v]%2:
                return self.l[v]
        else:
            raise StopIteration
o1=OddList([1,2,3,4,5,6,7,8,9,0])
for i in o1:
    print(i)