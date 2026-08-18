class Employee:
    company="Techi"
    bonus=0.2
    def __init__(self,name,exp,salary):
        self.name=name
        self.experience=exp
        self.salary=salary
    def final_salary(self):
        k=self.salary+(self.salary *self.bonus)
        print(k)
    def change_exp(self,new):
        self.experience=new
        self.display()
    def display(self):
        print(f"Name: {self.name}")
        print(f"Experience: {self.experience}")
        print(f"Salary: {self.salary}")
    def change_name(self,new_name):
        self.name=new_name
        self.display()
e1=Employee("Ramu",1,100000)
e1.final_salary()
e1.change_exp(15)
e1.change_name("Shivani")
print(e1.company)

