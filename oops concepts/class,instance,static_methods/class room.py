class Room:
    company="CVCORP"
    def __init__(self,f,l,b,ch,wifi,ac):
        self.f=f
        self.l=l
        self.b=b
        self.ch=ch
        self.wifi=wifi
        self.ac=ac
R1=Room(6,7,1,59,True,1)
R2=Room(9,8,1,60,True,1)
print(R1.__dict__)
print(R1)
print(R2)
print(R1.__new__)
print(R2.__new__)
print(R1.__init__)
print(Room.company)
print(R1.company)
print(R2.company)
