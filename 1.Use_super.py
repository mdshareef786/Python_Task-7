# Task 1: Use super() properly
# Modify constructors so child classes reuse parent initialization.
# Requirement:
# User should have name and id
# Student adds dept and fees
# Faculty adds salary
# TempFaculty adds duration
# Expected:
# class Student(User):
#     def __init__(self, name, id, dept, fees):
#         super().__init__(name, id)
#         self.dept = dept
#         self.fees = fees


class College:
    def __init__(self, name, id):
        self.name = name
        self.id = id

class Student(College):
    def __init__(self, name, id, dept, fees):
        super().__init__(name, id)
        self.dept = dept
        self.fees = fees
    
class Faculty(College):
    def __init__(self, name, id, salary):
        super().__init__(name, id)
        self.salary = salary

class TempFaculty(Faculty):
    def __init__(self, name, id, salary, duration):
        super().__init__(name, id,salary)
        self.duration = duration

stud = Student("Rahim", 1001, "CSE", 80000)
facul = Faculty("Afiya", 101, 60000)
tempfac = TempFaculty("Sujith", 2001, 40000, "6 Months")

print(f"The student name is {stud.name}, his ID is {stud.id}, his department is {stud.dept}, his fees is {stud.fees}.")
print(f"The faculty name is {facul.name}, her ID is {facul.id}, her salary is {facul.salary} per month.")
print(f"The temparary faculty name is {tempfac.name}, his ID is {tempfac.id}, his salary is {tempfac.salary}, he will work tempararly for {tempfac.duration} in our college.")