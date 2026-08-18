class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.balance=balance
    def deposit(self,new):
        self.balance=self.balance+new
        print("Balance After Deposit:",self.balance)
    def withdraw(self,amount):
        self.balance=self.balance-amount
        print("Balance After Withdrawal:",self.balance)
    def display(self):
        print("Name: ",self.account_holder)
        print("New Balance is:",self.balance)
a1=BankAccount("Kalyani",15000)
a1.display()
a1.deposit(5000)
a1.display()
a1.withdraw(2000)
a1.display()