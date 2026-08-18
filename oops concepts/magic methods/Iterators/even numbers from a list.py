# 5.	Create an custom iterator that returns only even numbers from a given list.
class EvenList:
    def __init__(self,l):
        self.l=l
        self.current=0
    def __iter__(self):
        return self
    def __next__(self):
        while self.current<len(self.l):
            v=self.current
            self.current+=1
            if self.l[v]%2==0:
                return self.l[v]
        else:
            raise StopIteration
e1=EvenList([1,2,3,4,5,6])
for i in e1:
    print(i)