# Q4. Build a Loan class that:
# •	Has a common interest rate for all loans.
# •	Each object stores borrower name and principal.
# •	Calculates total payable amount.
# •	Provides a function to update the interest rate.
# •	Provides a static function to check loan eligibility (e.g., salary > certain threshold).
# Demonstrate:
# 1.	Creating multiple loan accounts.
# 2.	Updating interest rates.
# 3.	Checking eligibility and total repayment for borrowers.
class Loan:
    interest=20
    def __init__(self,borrower_name,principal_amount,salary):
        self.borrower_name=borrower_name
        self.principal_amount=principal_amount
        self.salary=salary
    def total_payable(self):
        if self.check_eligibility(self.salary):
            k=self.principal_amount+(self.principal_amount*1*Loan.interest)/100
            return k
        else:
            return "invalid salary"
    @classmethod
    def update_interest(cls,new_interest):
        cls.interest=new_interest
    @staticmethod
    def check_eligibility(salary):
        return salary>=20000
l1=Loan("x",50000,90000)
l2=Loan("y",10000,10000)
l3=Loan("z",40000,80000)
print(l1.total_payable())
print(l2.total_payable())
print(l3.total_payable())
Loan.update_interest(10)
print(l1.total_payable())
print(l2.total_payable())
print(l3.total_payable())