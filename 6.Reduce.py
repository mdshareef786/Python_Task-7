# Task 6: Use reduce()
# Aggregate data.
# Requirement:
# Calculate total salary of all faculty
# Calculate total fees collected
# Example:
# from functools import reduce

# total_fees = reduce(lambda acc, s: acc + int(s.fees), students, 0)


from abc import ABC, abstractmethod
from functools import reduce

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


total_fees = reduce(lambda acc, s: acc + s.fees, students, 0)
print(f"Total fees collected : ₹{total_fees}")

total_salary = reduce(lambda acc, f: acc + f.salary, faculty, 0)
print(f"Total salary paid    : ₹{total_salary}")

print()

max_fees = reduce(lambda acc, s: acc if acc > s.fees else s.fees, students, 0)
print(f"Highest student fees : ₹{max_fees}")

min_salary = reduce(lambda acc, f: acc if acc < f.salary else f.salary, faculty, faculty[0].salary)
print(f"Lowest faculty salary: ₹{min_salary}")

print()

avg_fees = reduce(lambda acc, s: acc + s.fees, students, 0) / len(students)
print(f"Average student fees : ₹{avg_fees}")

avg_salary = reduce(lambda acc, f: acc + f.salary, faculty, 0) / len(faculty)
print(f"Average faculty salary: ₹{avg_salary}")