from threading import Thread, current_thread
import time

class Test1(Thread):
    def run(self):
        for i in range(5):
            print(f"Hello...{current_thread().name}")
            time.sleep(0.6)

class Test2(Thread):
    def run(self):
        for i in range(5):
            print(f"Hello...{current_thread().name}")
            time.sleep(0.6)

t1 = Test1()
t2 = Test2()

t1.start()
t2.start()