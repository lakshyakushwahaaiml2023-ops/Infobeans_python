'''61. Shape Drawing Application
Problem Statement

A drawing app supports multiple shapes.

Create abstract class Shape.

Child:

Circle
Rectangle
Triangle

Each implements:

draw()
area()'''

from abc import ABC, abstractmethod
import time

class Shape(ABC):

  @abstractmethod
  def draw(self):
    pass

class Circle(Shape):
  def __init__(self, radius):
    self.__radius = radius

  def draw(self):
    for i in range(-self.__radius, self.__radius + 1):
      for j in range(-self.__radius, self.__radius + 1):
        if abs((i*i) + (j*j) - (self.__radius * self.__radius)) <= self.__radius:
          print("*", end = "")
        else:
          print(" ", end = "")
      time.sleep(0.2)
      print()

class Rectangle(Shape):

  def __init__(self, length, breadth):
    self.__length = length
    self.__breadth = breadth

  def draw(self):
    for i in range(self.__length + 1):
      for j in range(self.__breadth + 1):
        if i == 0 or i == self.__length:
          print("_", end = "")
        elif j == 0 or j == self.__breadth:
          print("|", end = "")
        else:
          print(" ", end  = "")
      print()

class Triangle(Shape):
  def __init__(self, height, base):
    self.__height = height
    self.__base = base

  def draw(self):
    # left_k = self.__base // 2 - 1
    # right_k = self.__base // 2
    # for i in range(self.__height + 1):
    #   for j in range(self.__base + 1):
    #     if i == self.__height:
    #       print("-", end = "")
    #     elif j == left_k:
    #       print("/", end="")
    #     elif j == right_k:
    #       print("\\", end = "")
    #     else:
    #       print(" ", end = "")
    #   print()
    #   left_k -= 1
    #   right_k += 1

    for i in range(self.__height + 1):
      for j in range(self.__base + 1):
        if i == self.__height:
          print("*", end = "")
        elif j == self.__base // 2 - i:
          print("*", end = "")
        elif j == self.__base //2 + i:
          print("*", end = "")
        else:
          print(" ", end = "")
      print()

t = Triangle(20, 39) # for symmetric trainge --> base = height * 2 - 1
t.draw()
