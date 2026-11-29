'''51. Employee Bonus Calculator
Problem Statement

A company gives bonuses differently based on employee type.

Create:

abstract class Employee
child classes:
Developer
Manager
Intern

Rules:

Developer → 20% bonus
Manager → 35% bonus
Intern → fixed ₹5000 bonus
Requirements

Methods:

calculate_bonus()
display_details()
Concepts
Abstract class
Method overriding
Business logic
'''

from abc import ABC, abstractmethod

class Employee(ABC):

  @abstractmethod
  def calc_bonus():
    pass

  @abstractmethod
  def display(self):
    pass

class Developer(Employee):
  def __init__(self, id, name, sal):
    self.__id = id
    self.__name = name
    self.__sal = sal
    self.__bonus = Developer.calc_bonus(self.__sal)

  @staticmethod
  def calc_bonus(sal):
    return sal * 0.2

  def display(self):
    print(f"{self.__id} | {self.__name} | Role: Developer | Salary: {self.__sal} Rs | Bonus: {self.__bonus} Rs")

class Manager(Employee):
  def __init__(self, id, name, sal):
    self.__id = id
    self.__name = name
    self.__sal = sal
    self.__bonus = Manager.calc_bonus(self.__sal)

  @staticmethod
  def calc_bonus(sal):
    return sal * 0.35

  def display(self):
    print(f"{self.__id} | {self.__name} | Role: Manager | Salary: {self.__sal} Rs | Bonus: {self.__bonus} Rs")

class Intern(Employee):
  def __init__(self, id, name, sal):
    self.__id = id
    self.__name = name
    self.__sal = sal
    self.__bonus = Intern.calc_bonus()

  @staticmethod
  def calc_bonus():
    return 5000

  def display(self):
    print(f"{self.__id} | {self.__name} | Role: Intern | Salary: {self.__sal} Rs | Bonus: {self.__bonus} Rs")

d = Developer("1001", "Lakshya", 200000)
d.display()
print()
m = Manager("1002", "Diksha", 400000)
m.display()
print()
i = Intern("1003", "Ishant", 20000)
i.display()
print()
