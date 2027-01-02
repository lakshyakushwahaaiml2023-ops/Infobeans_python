'''Q15. Thread-safe shared counter

Create a counter class with:
- increment()
- decrement()
- get_value()
Execute 10 threads, each performing 10,000 operations.

Ensure the final result is correct using synchronization.
'''

from threading import Thread, Lock

class Counter :

    target = 0
    lock = Lock()

    def increment(self):
        with Counter.lock:
            for i in range(10000):
                Counter.target += 1

    def decrement(self):
        with Counter.lock:
            for i in range(10000):
                Counter.target -= 1

    def get_value(self):
        print("Final value...", Counter.target)
c = Counter()

threads = [Thread(target = c.increment) for _ in range(8)]
threads2 = [Thread(target = c.decrement) for _ in range(2)]

for i in threads + threads2:
    i.start()
    i.join()

c.get_value()