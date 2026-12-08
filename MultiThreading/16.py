'''Q16. Producer-Consumer Problem

Create two threads:
- Producer generates numbers from 1 to 10.
- Consumer consumes the generated numbers.
Use queue.Queue for thread-safe communication.'''


import threading
from queue import Queue
import time

q =  Queue(maxsize=3)

def producer():
    for i in range(1, 6):
        print("Producing:", i)
        q.put(i)
        time.sleep(1)


def consumer():
    for i in range(1, 6):
        item = q.get() 
        print("Consuming:", item)
        q.task_done()
        time.sleep(2)


t1 = threading.Thread(target=producer)
t2 = threading.Thread(target=consumer)

t1.start()
t2.start()

t1.join()
t2.join()

print("All tasks completed")
