'''Q10. Implement Lock

Create a bank account class with:
balance = 10000



Create two threads:
- Thread 1 withdraws ₹7000.
- Thread 2 withdraws ₹5000.
Use Lock to prevent inconsistent balance updates.'''

import threading

class Account:

  __bal = 10000
  
  def __init__(self, acno, name):
    self.__acno = acno
    self.__name = name
    self.__lock = threading.Lock()
    

  def withdraw(self, amnt):

    with self.__lock:
      if Account.__bal >= amnt:
        print(f"{amnt} withdrawn succesfully by: {self.__acno} | {self.__name}")
        Account.__bal -= amnt
      else:
        print("Insufficient balance...")


class Thread1(threading.Thread):
  def __init__(self, amnt, acno, name):
    super().__init__()
    self.__amnt = amnt
    self.__user = Account(acno, name)

    
  def run(self):
    self.__user.withdraw(self.__amnt)
    
t1 = Thread1(7000, 1001, "Lakshya")
t2 = Thread1(5000, 1002, "Diksha")

t1.start()
t2.start()
    
    

t1 = Account
