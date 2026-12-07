'''Q9. Demonstrate race condition

Create a global variable:
counter = 0



Create two threads that increment the counter 1,000,000 times each.
- Execute without a lock.
- Execute with a lock.
- Compare the results.'''

import threading
counter = 0
lock = threading.Lock()

def increment():
  global counter
  for i in range(1000000): counter += 1


def increment_w_lock():
    global counter

    for i in range(1000000):
      with lock:
        counter += 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print(counter)
