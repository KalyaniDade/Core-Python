class Theatre:
    def __init__(self,movie,tickets):
        self.movie=movie
        self.tickets=tickets
        self.tickets_booked=0
    def ticket_booked(self,new):
        if self.tickets>new:
            self.tickets_booked+=new
        else:
            print("invalid")
    def __str__(self):
        return f"Movie:{self.movie}\nTickets Booked:{self.tickets_booked}"
    def __repr__(self):
        return f"{self.tickets_booked}"
t1=Theatre("hello",250)
t2=Theatre("lenin",200)
t3=Theatre("legend",500)
t1.ticket_booked(10)
t2.ticket_booked(201)
t3.ticket_booked(9)
l=[t1,t2,t3]
print(l)