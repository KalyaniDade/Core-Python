# Q3. Create an Employee class that:
# •	Keeps a minimum experience required for promotion (shared across all employees).
# •	Stores employee name, experience, and department.
# •	Has a method to check eligibility for promotion.
# •	Provides a function to update promotion criteria globally.
# •	Offers a general tool that checks if a given department is valid (like “HR”, “Tech”, “Admin”).
# Demonstrate:
# 1.	Creating employees from different departments.
# 2.	Changing promotion criteria.
# 3.	Displaying eligibility results and department validation.
class Employee:
    min_exp=5
    def __init__(self,name,exp,dept):
        self.name=name
        self.exp=exp
        self.dept=dept
    def eligible(self):
        if self.is_valid_dept(self.dept):
            if self.exp>=Employee.min_exp:
                print(f"{self.name} is eligible for promotion")
            else:
                print(f"{self. name} is not Eligible to promotion")
        else:
            print("Deparment is not valid")
    @classmethod
    def promotion(cls,new):
        cls.min_exp=new
    @staticmethod
    def is_valid_dept(dept):
        return dept in ["hr","tech","admin"]
e1=Employee("xxx",8,"hr")
e2=Employee("yyy",6,"sales")
Employee.promotion(4)
e1.eligible()
e2.eligible()

