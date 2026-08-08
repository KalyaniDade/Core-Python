class Course:
    total_courses=0
    min_duration=5
    def __init__(self,title,duration,enrolled_students):
        self.title=title
        self.duration=duration
        self.enrolled_students=enrolled_students
        Course.total_courses+=1
    def enroll(self,new_student):
        if self.check(self.duration):
            if self.duration>=Course.min_duration:
                self.enrolled_students+=new_student
                return self.enrolled_students
            else:
                return "invalid Duration"
        else:
            return "duration must be valid"
    @classmethod
    def update_min(cls,new_duration):
        cls.min_duration=new_duration
    @staticmethod
    def check(duration):
        return 0<=duration<=12
c1=Course("Python", 9, 10)
c2=Course("Java", 1, 20)
print(c1.enroll(4))
print(c2.enroll(3))
Course.update_min(4)
print(c1.enroll(4))
print(c2.enroll(3))
