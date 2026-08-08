class Member:
    shared_bmi_limit=20
    def __init__(self,name,height,weight):
        self.name=name
        self.height=height
        self.weight=weight
    def calculate(self):
        if self.check(self.height,self.weight):
            bmi=self.weight/(self.height**2)
            if bmi>Member.shared_bmi_limit:
                return "Not Fit"
            return "Fit"
        else:
            return "Height and Weight must be valid"
    @classmethod
    def update(cls,new):
        cls.shared_bmi_limit=new
    @staticmethod
    def check(height,weight):
        return height>0 and weight>0
m1=Member("kalyani",12,65)
m2=Member("sony",1.1,43)
print(m1.calculate())
print(m2.calculate())
Member.update(10)
print(m1.calculate())
print(m2.calculate())





