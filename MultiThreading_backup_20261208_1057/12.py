'''Q12. Demonstrate RLock

Create a class BankAccount.

Implement:
- deposit()
- withdraw()
- display_balance()
Make withdraw() call display_balance() internally.

Use RLock to avoid deadlock when the same thread acquires the same lock again.'''

import threading

class Account:

  __bal = 10000
  __lock = threading.RLock()
  
  def __init__(self, acno, name):
    self.__acno = acno
    self.__name = name

  def withdraw(self, amnt):
    
    with Account.__lock:
      if Account.__bal < amnt:
        print("Insufficient balance...")
        self.display_bal()
      else:
        print("Amount withdrawn succesfully...by ", self.__name)
        Account.__bal -= amnt
        self.display_bal()
  
  def display_bal(self):
    with Account.__lock:
      print(f"Current balance: {Account.__bal} Rs.")  

class Thread1(threading.Thread):
  def __init__(self, acno, name, amnt):
    super().__init__()
    self.__user = Account(acno, name)
    self.__amnt = amnt

  def run(self):
    self.__user.withdraw(self.__amnt)

t1 = Thread1(1001, "Lakshya", 7000)
t2 = Thread1(1002, "Diksha", 5500)

t1.start()
t2.start()
