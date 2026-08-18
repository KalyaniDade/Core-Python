# 8.	Create an custom iterator that prints each character of a string one by one.
class String:
    def __init__(self,s):
        self.s=s
        self.current=0
    def __iter__(self):
        return self
    def __next__(self):
        while self.current<len(self.s):
            v=self.current
            self.current+=1
            return self.s[v]
        raise StopIteration
s1=String("kalyani")
for i in s1:
    print(i)