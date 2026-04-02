# Task 4: Use map()
# Transform data.
# Requirement:
# Extract only student names using map
# Example:
# names = list(map(lambda s: s.name, students))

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


names = list(map(lambda s: s.name, students))
print("Student names:")
print(names)

print()

ids = list(map(lambda s: s.id, students))
print("Student IDs:")
print(ids)

print()

faculty_names = list(map(lambda f: f.name, faculty))
print("Faculty names:")
print(faculty_names)

print()

upper_names = list(map(lambda s: s.name.upper(), students))
print("Student names (uppercase):")
print(upper_names)

print()

summaries = list(map(lambda s: s.get_details(), students))
print("Student summaries via map:")
for summary in summaries:
    print(" ", summary)
