class Student:
    college = "JITS"
    def __init__(self,name,roll,marks):
        self.name=name
        self.roll=roll
        self.marks=marks
    def update_marks(self,new_marks):
        self.marks=new_marks
    def display(self):
        print(f"College:{Student.college}")
        print(f"Name:{self.name}")
        print(f"Roll Number:{self.roll}")
        print(f"Marks:{self.marks}")
    @classmethod
    def change_college(cls,new_college):
        cls.college=new_college
s1 = Student("Kalyani", 101, 90)
s2 = Student("Mithra", 102, 85)
s1.display()
s2.display()
s1.update_marks(95)
s1.display()
s2.display()
Student.change_college("CVCORP")
s1.display()
s2.display()