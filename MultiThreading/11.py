'''Q11. Multiple threads with one Lock

Create four threads that access a shared list.

Each thread should:
- Acquire a lock.
- Append 5 elements to the list.
- Release the lock.
Verify the final list length.
'''

import threading

res = []
lock = threading.Lock()

def fun(start):
  for i in range(start, start + 5):
    with lock:
      res.append(i)

t1 = threading.Thread(target = fun, args = [1])
t2 = threading.Thread(target = fun, args = [100])
t3 = threading.Thread(target = fun, args = [10000])
t4 = threading.Thread(target = fun, args = [50000])

t1.start()
t2.start()
t3.start()
t4.start()

t1.join()
t2.join()
t3.join()
t4.join()

print(res)
  
