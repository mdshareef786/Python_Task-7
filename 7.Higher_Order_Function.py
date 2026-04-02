# Task 7: Higher Order Function
# Create a function that accepts another function.
# Requirement:
# Create function process_users(users, func)
# Apply any operation (map/filter)
# Example:
# def process_users(users, func):
#     return list(map(func, users))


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



def process_users(users, func):
    return list(map(func, users))

def filter_users(users, condition):
    return list(filter(condition, users))

def aggregate_users(users, func, initial=0):
    return reduce(func, users, initial)




def get_name(user):
    return user.name

def get_details(user):
    return user.get_details()

def is_high_fee(student):
    return student.fees > 50000

def is_high_salary(faculty):
    return faculty.salary > 50000

def sum_fees(acc, student):
    return acc + student.fees

def sum_salary(acc, faculty):
    return acc + faculty.salary



print("1. Extract names using lambda:")
print(process_users(students, lambda s: s.name))

print()

print("2. Extract names using named function:")
print(process_users(students, get_name))

print()

print("3. Get details of all faculty:")
for detail in process_users(faculty, get_details):
    print(" ", detail)

print()

print("4. Filter high-fee students using lambda:")
for s in filter_users(students, lambda s: s.fees > 50000):
    print(" ", s.get_details())

print()

print("5. Filter high-salary faculty using named function:")
for f in filter_users(faculty, is_high_salary):
    print(" ", f.get_details())

print()

total_fees   = aggregate_users(students, sum_fees,   initial=0)
total_salary = aggregate_users(faculty,  sum_salary, initial=0)
print(f"6. Total fees   : ₹{total_fees}")
print(f"   Total salary : ₹{total_salary}")

print()

print("7. Names of high-fee students (chained HOFs):")
high_fee     = filter_users(students, is_high_fee)
high_fee_names = process_users(high_fee, get_name)
print(high_fee_names)