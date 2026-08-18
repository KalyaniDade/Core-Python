# 9.	Create an custom iterator that prints the characters of a string in reverse order.
class ReverseString:
    def __init__(self,s):
        self.s=s
        self.current=len(self.s)-1
    def __iter__(self):
        return self
    def __next__(self):
        while 0<=self.current<len(self.s):
            v=self.current
            self.current-=1
            return self.s[v]
        raise StopIteration
r1=ReverseString("kalyani")
for i in r1:
    print(i)

