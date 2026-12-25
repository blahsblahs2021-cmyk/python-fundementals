class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def is_passing(self):
        return self.grade >= 10     

student = Student('Ahmed', 15)
print(f"{student.name}") 
print("Is passing: ",student.is_passing())