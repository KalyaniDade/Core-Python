# Q1. Create a class Student that:
# •	Keeps track of the total number of students created.
# •	Determines whether a student passed or failed based on a shared passing mark.
# •	Provides a method to curve marks by increasing everyone’s marks by a percentage.
# •	Has a utility to convert marks (0–100) into letter grades (A, B, C, etc.).
class Student:
    total_students=0
    passing=40
    students=[]
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        Student.total_students+=1
        self.students.append(self)
    def passed(self):
        grade=self.grade(self.marks)
        if self.marks>=Student.passing:
            print(f"{self.name} passed with {self.marks} and grade is {grade}")
        else:
            print(f"{self.name} Failed with {self.marks} and grade is {grade}")
    @classmethod
    def change(cls,percent):
        for student in cls.students:
            student.marks=student.marks+(student.marks*percent/100)

    @staticmethod
    def grade(marks):
        if marks>=90:
            return "A"
        elif marks>=80:
            return "B"
        elif marks>=70:
            return "C"
        elif marks>=60:
            return "D"
        elif marks>=40:
            return "E"
        else:
            return "F"
s1=Student("xxx",90)
s2=Student("yyy",30)
s1.passed()
s2.passed()
Student.change(10)
s1.passed()
s2.passed()
print(f"Total students:{Student.total_students}")






