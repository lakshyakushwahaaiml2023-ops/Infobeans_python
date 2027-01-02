'''Q2. Thread using Thread class

Create a class NumberThread by inheriting from Thread.
- Override the run() method.
- Print numbers from 1 to 20.
- Create and start three objects of this class.'''

from threading import Thread,current_thread
class NumberThread(Thread):
    def run(self):
        for num in range(1,21):
            print(num, current_thread().name)

t1 = NumberThread()
t2 = NumberThread()
t3 = NumberThread()

t1.start()
t2.start()
t3.start()