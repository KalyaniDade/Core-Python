# Write a class Employee with a class variable employee_count = 0. Every time an
# Employee object is created in __init__, increment the count. After creating 4
# employees, print Employee.employee_count to verify it is 4.
class Employee:
    employee_count=0
    def __init__(self,name,salary):
        global employee_count
        self.name=name
        self.salary=salary
        Employee.employee_count+=1

e1=Employee("Ramu",50000)
e2=Employee("somu",80000)
e3=Employee("su",100000)
e4=Employee("Sita",70000)
print(Employee.employee_count)

