class ATM:
    bank="sbi"
    def __init__(self,acc,balance):
        self.acc=acc
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
    def withdraw(self,amo):
        if amo>self.balance:
            print("Insufficient Balance")
        else:
            self.balance-=amo
    def get_balance(self):
        print(self.balance)
    @classmethod
    def change(cls,new):
        cls.bank=new
        print("Bank",cls.bank)
    def display(self):
        print("Name",self.acc)
        print("Balance",self.balance)

a1=ATM("Kalyani",10000)
a2=ATM("Mithra",5000)
a1.deposit(2000)
a1.withdraw(3000)
a1.get_balance()
ATM.change("HDFC")
a1.display()
a2.display()