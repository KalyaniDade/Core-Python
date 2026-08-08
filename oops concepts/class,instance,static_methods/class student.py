class Student:
    batch="PY16"
    total=0
    def __init__(self,name,age,college,branch,grade):
        self.name=name
        self.age=age
        self.college=college
        self.branch=branch
        self.grade=grade
        Student.total+=1
S1=Student("Kalyani",22,"JITS","CSE","A")
S2=Student("shivani",21,"JITS","CSE","A")
print(S1.college)
print(S1.__dict__)
print(S2.__dict__)
print(S2.age)
print(Student.total)
print(Student.batch)