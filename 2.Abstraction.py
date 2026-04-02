# Task 2: Apply Abstraction
# Create an abstract base class.
# Requirement:
# Create AbstractUser using ABC
# Add abstract method get_details()
# All child classes must implement it
# Example expectation:
# from abc import ABC, abstractmethod

# class AbstractUser(ABC):
#     @abstractmethod
#     def get_details(self):
#         pass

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
        return f"Student name : {self.name} | Student ID: {self.id} | Student Dept: {self.dept} Student Fees: {self.fees}"


class Faculty(AbstractUser):
    def __init__(self, name, id, salary):
        super().__init__(name, id)
        self.salary = salary

    def get_details(self):
        return f"Faculty name : {self.name} | Faculty ID: {self.id} | Faculty Salary: {self.salary}"


class TempFaculty(Faculty):
    def __init__(self, name, id, salary, duration):
        super().__init__(name, id, salary)
        self.duration = duration

    def get_details(self):
        return f"Temparary Faculty name : {self.name} | Temparary Faculty ID: {self.id} | Temparary Faculty Salary: {self.salary} | Temparary Faculty Duration: {self.duration}"


stud    = Student("Jai", 2002, "ARTS", 25000)
facul   = Faculty("Lava", 1450, 40000)
tempfac = TempFaculty("Kusa", 12345, 20000, "1 Year")

print(stud.get_details())

print(facul.get_details())

print(tempfac.get_details())