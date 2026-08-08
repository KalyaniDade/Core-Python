# Q10. Create a class Student with:
# •	class variable passing_marks = 40
# •	instance attributes name, marks
# •	instance method result() → prints pass/fail using class variable
# •	class method update_passing_marks(cls, new_marks)
# •	static method grade_category(marks) → returns "A", "B", "C" based on score ranges
# Use all three in a program that:
# 1.	Creates students
# 2.	Updates the passing criteria
# 3.	Displays grade category and result
class Student:
    passing_marks=40
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def result(self):
        grade=self.grade_category(self.marks)
        if self.marks>=Student.passing_marks:
            return f"Pass {grade}"
        else:
            return f"Fail {grade}"
    @classmethod
    def update(cls,new):
        cls.passing_marks=new
    @staticmethod
    def grade_category(marks):
        if marks>=90:
            return "A"
        elif marks>70:
            return "B"
        else:
            return "C"
s1=Student("x",90)
s2=Student("y",30)
print(s1.result())
print(s2.result())
Student.update(30)
print(s1.result())
print(s2.result())
