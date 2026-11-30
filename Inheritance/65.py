'''15. Payment Processing System
Problem Statement

Payment methods process payments differently.

Create:

abstract class Payment

Child:

CreditCard
DebitCard
UPI
'''

from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass

class CreditCard(Payment):
    def __init__(self, amnt):
        self.__amnt = amnt

    def pay(self):
        print(f"{self.__amnt} payed using Credit Card...")

class DebitCard(Payment):
    def __init__(self, amnt):
        self.__amnt = amnt

    def pay(self):
        print(f"{self.__amnt} payed using Debit Card...")

class UPI(Payment):
    def __init__(self, amnt):
        self.__amnt = amnt

    def pay(self):
        print(f"{self.__amnt} payed using UPI...")

