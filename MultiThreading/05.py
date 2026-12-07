'''Q5. Use join()

Create two threads:
- First thread prints numbers 1–10.
- Second thread prints numbers 11–20.
Ensure the main thread waits until both threads finish before printing Main thread completed.'''

import threading

def fun1():
    for i in range(1, 11):
        print(f"{i} --> {threading.current_thread().name}")

def fun2():
    for i in range(11, 21):
        print(f"{i} --> {threading.current_thread().name}")

t1 = threading.Thread(target = fun1)
t2 = threading.Thread(target = fun2)

t1.name = "Thread - 1"
t2.name = "THread - 2"

t1.start()
t1.join()
t2.start()

