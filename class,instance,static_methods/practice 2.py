# Q2. Create a class Employee with attributes name and company_name = "TechCorp".
# Add a class method change_company(cls, new_name) to update the company name for all employees.
# Demonstrate how this change affects all instances.
class Employee :
    company_name="Techcorp"
    def __init__(self,name):
        self.name=name
    @classmethod
    def update(cls,new):
        cls.company_name=new
e1=Employee("x")
e2=Employee("y")
print(e1.company_name)
print(e2.company_name)
Employee.update("Cvcorp")
print(e1.company_name)
print(e2.company_name)
