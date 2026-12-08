'''Q13. Demonstrate Deadlock

Create two locks:
lock1 = Lock()lock2 = Lock()



Create two threads:
- Thread 1 acquires lock1 and then tries to acquire lock2.
- Thread 2 acquires lock2 and then tries to acquire lock1.
Observe the deadlock. Then fix it by acquiring locks in a consistent order.
'''

from threading import Thread,Lock
lock1 = Lock()
lock2 = Lock()

def task ():
    lock1.acquire()
    print("Good Morning.....")
    lock2.acquire()
    print("Task 1 finished!!!!!!!!!")
    # lock1.release()
    # lock2.release()

def tasks ():
    lock2.acquire()
    print("Good Evening.....")
    lock1.acquire()
    print("Task 2 finished!!!!!!!!!")
    # lock2.release()
    # lock1.release()

t1 = Thread(target=task)
t2 = Thread(target=tasks)

t1.start()
t2.start()