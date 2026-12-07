'''Q4. Identify the current thread

Create five threads and print:
- Thread name.
- Thread ID.
- Whether the thread is alive.
- Main thread name.
Use current_thread(), getName() alternatives where appropriate, ident, and is_alive().'''

import threading
import time


def fun(name):
    for i in range(10):
        print(f"Hello {name} | {threading.current_thread().name} | {threading.current_thread().ident} | {threading.current_thread().is_alive()}")
        time.sleep(0.3)

t1 = threading.Thread(target = fun, args = ["Lakshya"])
t2 = threading.Thread(target = fun, args = ["Diksha"])
t3 = threading.Thread(target = fun, args = ["Riya"])
t4 = threading.Thread(target = fun, args = ["Monty"])
t5 = threading.Thread(target = fun, args = ["Kunal"])

t1.name = "Thread 1"
t2.name = "Thread 2"

(f"Main thread -> {threading.current_thread().name}")
t1.start()
t2.start()
t3.start()
t4.start()
t5.start()

