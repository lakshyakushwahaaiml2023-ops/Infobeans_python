'''Q6. Thread with arguments

Create a function that accepts:
- Student name.
- Roll number.
- Marks.
Execute the function using a thread and pass arguments using args.
'''

from threading import Thread
def student(name, rno, marks):
    print("Student Name -->", name)
    print("Roll No -->", rno)
    print("Marks -->", marks)

t1 = Thread(target=student,args=["Diksha",23,89])
t1.start()