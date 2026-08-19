class Even:
    def __init__(self,s):
        self.s=s
        self.current=0
    def __iter__(self):
        return self
    def __next__(self):
        while self.current<len(self.s):
            v=self.current
            self.current+=1
            if v%2==0:
                return self.s[v]
        else:
            raise StopIteration
e1=Even("Kalyani")
for i in e1:
    print(i)