class Vehicle:
    ser_charge_rate=20
    def __init__(self,model,kilometers_run,service_history):
        self.model=model
        self.kilometers_run=kilometers_run
        self.service_history=service_history
    def service_charge(self):
        if Vehicle.eligible(self.model):
            k=self.kilometers_run*Vehicle.ser_charge_rate
            return k
        else:
            return "not eligible"
    @classmethod
    def update_service_rate(cls,new_rate):
        cls.ser_charge_rate=new_rate
    @staticmethod
    def eligible(model):
        cur_year=2026
        age=cur_year-model
        return age<=15
v1=Vehicle(2018,60,6)
v2=Vehicle(2008,80,9)
print(v1.service_charge())
print(v2.service_charge())
Vehicle.update_service_rate(30)
print(v1.service_charge())
print(v2.service_charge())