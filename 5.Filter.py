# Task 5: Use filter()
# Filter data.
# Requirement:
# Get students with fees > 50000
# Get faculty with salary > 30000
# Example:
# high_fee_students = list(filter(lambda s: int(s.fees) > 50000, students))

from abc import ABC, abstractmethod

class AbstractUser(ABC):
    def __init__(self, name, id):
        self.name = name
        self.id = id

    @abstractmethod
    def get_details(self):
        pass


class Student(AbstractUser):
    def __init__(self, name, id, dept, fees):
        super().__init__(name, id)
        self.dept = dept
        self.fees = fees

    def get_details(self):
        return f"Student | {self.name} | ID: {self.id} | Dept: {self.dept} | Fees: {self.fees}"


class Faculty(AbstractUser):
    def __init__(self, name, id, salary):
        super().__init__(name, id)
        self.salary = salary

    def get_details(self):
        return f"Faculty | {self.name} | ID: {self.id} | Salary: {self.salary}"


class TempFaculty(Faculty):
    def __init__(self, name, id, salary, duration):
        super().__init__(name, id, salary)
        self.duration = duration

    def get_details(self):
        return f"TempFaculty | {self.name} | ID: {self.id} | Salary: {self.salary} | Duration: {self.duration}"


students = [
    Student("Rahim",  1001, "CSE", 80000),
    Student("Priya",  1002, "ECE", 45000),
    Student("Arjun",  1003, "ME",  62000),
    Student("Sneha",  1004, "IT",  30000),
]

faculty = [
    Faculty("Afiya",   101, 60000),
    Faculty("Ramesh",  102, 85000),
    Faculty("Kavitha", 103, 47000),
    TempFaculty("Sujith", 2001, 40000, "6 Months"),
]


high_fee_students = list(filter(lambda s: s.fees > 50000, students))
print("Students with fees > 50000:")
for s in high_fee_students:
    print(" ", s.get_details())


print()

low_fee_students = list(filter(lambda s: s.fees <= 50000, students))
print("Students with fees <= 50000:")
for s in low_fee_students:
    print(" ", s.get_details())


print()


high_salary_faculty = list(filter(lambda f: f.salary > 50000, faculty))
print("Faculty with salary > 50000:")
for f in high_salary_faculty:
    print(" ", f.get_details())


print()

temp_only = list(filter(lambda f: isinstance(f, TempFaculty), faculty))
print("TempFaculty only:")
for f in temp_only:
    print(" ", f.get_details())
