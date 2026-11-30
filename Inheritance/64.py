'''64. Employee Attendance Tracker
Problem Statement

Attendance calculation differs.

Create:

abstract class Employee

Child:

FullTimeEmployee
PartTimeEmployee
ContractEmployee'''

from abc import ABC, abstractmethod

class Employee(ABC):

    @property
    def

    @abstractmethod
    def calculate_attendance(self):
        pass

    @abstractmethod
    def display_details(self):
        pass

class FullTimeEmployee(Employee):

    def __init__(self, name, emp_id, days_present):
        self.__name = name
        self.__emp_id = emp_id
        self.__salary = 0
        self.__days_present = days_present

    def calculate_attendance(self):
        return self.__days_present * 8 * 