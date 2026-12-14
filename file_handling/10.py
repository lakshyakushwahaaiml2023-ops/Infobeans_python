'''10. Student Record System

Store records like:

101 Rahul 85
102 Aman 90

Features:

Add student
Search student
Update marks'''

import pickle

class Student:

    def __init__(self,rno,name,marks):
        self.__rno = rno
        self.__name = name 
        self.__marks = marks 

    def __str__(self):
        return f"Roll No : {self.__rno}| Name : {self.__name} | Marks : {self.__marks}"

def write():
    try:
        with open("students.pkl","wb") as f:
            rno = input("Enter roll number: ")
            name = input("Enter name: ")
            marks = int(input("Enter marks: "))
            s = Student(rno, name, marks)
            pickle.dump(s, f)
            print("Dumping succesfull...")
    except OSError as e:
        print(e)

def read():
    try:
        with open("students.pkl","rb") as f:
            data = pickle.load(f)
            print(data)
    except OSError as e:
        print(e)

# write()
read()