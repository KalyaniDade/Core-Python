# # Q1. Create a class Student with instance attributes name and marks.
# # Add an instance method is_passed() that returns True if marks > 40.
# # Then create 2 student objects and print whether each has passed or failed.
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def is_passed(self):
        if self.marks>40:
            return True
        else:
            return False
s1=Student("Kalyani",11)
s2=Student("Mithra",90)
if s1.is_passed():
    print(f"{s1.name} has passed with {s1.marks}")
else:
    print(f"{s1.name} has failed with {s1.marks}")
if s2.is_passed():
    print(f"{s2.name} has passed with {s2.marks}")
else:
    print(f"{s2.name} has failed with {s2.marks}")

