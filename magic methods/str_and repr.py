class Emp:
    def __init__(self,name,salary,exp):
        self.name=name
        self.salary=salary
        self.exp=exp
    def __str__(self):
        return f"Name:{self.name}\nSalary:{self.salary}"
    def __repr__(self):
        return f"{self.name}"
e1=Emp("x",20000,1)
e2=Emp("y",30000,2)
e3=Emp("z",40000,3)
l=[e1,e2,e3]
print(l)