# Q9. Create a class BankAccount with:
# •	class variable bank_name
# •	instance variables holder and balance
# •	instance method deposit(amount)
# •	class method change_bank_name(cls, new_name)
# •	static method validate_amount(amount) → returns True if amount > 0
# Show transactions and how static + class methods work together.
class BankAccount:
    bank_name="SBI"
    def __init__(self,holder,balance):
        self.holder=holder
        self.balance=balance
    def deposit(self,amount):
        if BankAccount.validate_amount(amount):
            self.balance=self.balance+amount
            return self.balance
        else:
            return "invalid"
    @classmethod
    def change_bank_name(cls,new_name):
        cls.bank_name=new_name
    @staticmethod
    def validate_amount(amount):
        return amount>0
a1=BankAccount("Kalyani",20000)
a2=BankAccount("sony",1000)
print(a1.balance)
print(a2.balance)
print(a1.deposit(5000))
print(a2.deposit(-1))
BankAccount.change_bank_name("TGB")
print(a1.bank_name)



