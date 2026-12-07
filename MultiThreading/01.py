'''Q1. Create your first thread

Create a program that:
- Creates two threads.
- Thread 1 prints numbers from 1 to 10.
- Thread 2 prints alphabets from A to J.
- Both threads should execute concurrently.'''

from threading import Thread, current_thread
import time

class Thread1(Thread):
    def run(self):
        for i in range(1, 11):
            print(f"{current_thread().name} - {i}")
            time.sleep(0.5)

class Thread2(Thread):
    def run(self):
        for i in range(10):
            print(f"{current_thread().name} - {chr(65 + i)}")
            time.sleep(0.5)


t1 = Thread1(name = "Thread 1")
t2 = Thread2(name = "Thread 2")

t1.start()
t2.start()