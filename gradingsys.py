class Grading_system:
    def __init__(self,marks):
        self.marks=marks
    def getgrade(self):
        if self.marks>=90 and self.marks<=100:
            return 'A'
        elif self.marks>=80 and self.marks<90:
            return 'B'
        elif self.marks>=70 and self.marks<80:
            return 'C'
        elif self.marks>=60 and self.marks<70:
            return 'D'
        else:
            return 'F'
    def is_passed(self):
        if self.marks>=40:
            return True
        else:
            return False
student_marks=int(input("Enter the student's marks: "))
grading_system=Grading_system(student_marks)
grade=grading_system.getgrade()
passed=grading_system.is_passed()
print(f"The student's grade is: {grade}")
if passed:
    print("The student has passed.")
else:
    print("The student has failed.")    