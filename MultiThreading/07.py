'''Q7. Thread using target and class

Implement the same task using two approaches:
1. Thread(target=function)
2. Inheriting from Thread class.'''

from threading import Thread,current_thread
def num():
    for i in range(1,11):
        print(f"{i} --> {current_thread().name}")

class Number(Thread):
    def run(self):
        for i in range(1,11):
            print(f"{i} --> {current_thread().name}")

t1 = Thread(target=num)
t2 = Number()
t1.start()
t2.start()