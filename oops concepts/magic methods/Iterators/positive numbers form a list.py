# 7.	Create an custom iterator that returns only positive numbers from a list.
class Positive:
    def __init__(self,l):
        self.l=l
        self.current=0
    def __iter__(self):
        return self
    def __next__(self):
        while self.current<len(self.l):
            v=self.current
            self.current+=1
            if self.l[v]>0:
                return self.l[v]
        else:
            raise StopIteration
p1=Positive([1,-1,2,-2,3,-4,0,4,-4,5,-5,90])
for i in p1:
    print(i)
