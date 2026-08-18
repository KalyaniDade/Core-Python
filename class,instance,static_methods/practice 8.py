# Q8. Create a class Course with:
# •	class variable total_students
# •	instance variable student_name
# •	instance method enroll() → increments total_students
# •	class method show_total(cls) → prints total students
# •	static method is_eligible(age) → returns True if age ≥ 18
# Demonstrate enrolling multiple students and show total count.
class Course:
    total_students=0
    def __init__(self,student_name,age):
        self.student_name=student_name
        self.age=age
    def enroll(self):
        if self.is_eligible(self.age):
            Course.total_students+=1
            return Course.total_students
        else:
            return "invalid age"
    @classmethod
    def show_total(cls):
        print("Total Students:",cls.total_students)
    @staticmethod
    def is_eligible(age):
        return age>=18
s1=Course("kalyani",22)
s2=Course("Mithra",21)
s3=Course("Kavya",17)
s1.enroll()
s2.enroll()
s3.enroll()
Course.show_total()




