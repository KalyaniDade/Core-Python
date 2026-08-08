class Employee:
    company="Infosys"
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def display(self):
        print(f"Comapany: {Employee.company}")
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")
    @classmethod
    def change_company(cls,new_company):
        Employee.company=new_company
e1=Employee("XXX",20000)
e2=Employee("YYY",30000)
e1.display()
e2.display()
Employee.change_company("Google")
e1.display()
e2.display()



