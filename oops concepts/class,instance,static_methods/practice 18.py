class HotelRoom:
    bpn=500
    def __init__(self,room_number,nights_booked,guest_name):
        self.room_number=room_number
        self.nights_booked=nights_booked
        self.guest_name=guest_name
    def total_bill(self):
        if self.check(self.nights_booked):
            return self.nights_booked*HotelRoom.bpn
        else:
            return "invalid"
    @classmethod
    def update(cls,new_bpn):
        cls.bpn=new_bpn
    @staticmethod
    def check(nights_booked):
        return nights_booked>0
r1=HotelRoom(101,-1,"x")
r2=HotelRoom(102,5,"y")
print(r1.total_bill())
print(r2.total_bill())
HotelRoom.update(1000)
print(r1.total_bill())
print(r2.total_bill())