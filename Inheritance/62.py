'''62. Authentication System
Problem Statement

Users can login using multiple methods.

Create:

abstract class Authentication

Child:

OTPAuth
GoogleAuth
FingerprintAuth'''

from abc import ABC, abstractmethod
import random

class Authentication(ABC):

  @abstractmethod
  def login(self):
    pass

class OTPAuth(Authentication):
  def __init__(self):
    self.__otp = None

  def get_otp(self):
    try:
      p = input("Enter phone number: ")
      assert len(p) == 10
      
    finally:
      self.__otp = random.randint(1000, 9999)
      print(f"Your OTP for phone no. {p} --> {self.__otp}")
      
  def login(self):
    if self.__otp is None:
      self.get_otp()
    otp = int(input("Enter OTP: "))
    if otp == self.__otp:
      print("Authenticated succesfullly...")
    else:
      print("Wrong OTP...")
    
    
class GoogleAuth(Authentication):

  def __init__(self):
    self.__otp = None
  def get_otp(self):
    try:
      email = input("Enter email ID: ")
      assert "@" in email and "." in email
    # except AssertionError as e:
    #   print("Invalid Email...")
    finally:
      self.__otp = random.randint(1000, 9999)
      print(f"OTP sent via gmail to {email} --> {self.__otp}")
      
  def login(self):
    if self.__otp is None:
      self.get_otp()
    otp = int(input("Enter OTP: "))
    if otp == self.__otp:
      print("Authenticated succesfullly...")
    else:
      print("Wrong OTP...")

class FingerprintAuth(Authentication):
  def login(self):
    print("Authenticated succesfully using fingerprint...")

auths = {
  1 : OTPAuth(),
  2 : GoogleAuth(),
  3 : FingerprintAuth()
}
# auths[1].get_otp()
auths[2].login()
