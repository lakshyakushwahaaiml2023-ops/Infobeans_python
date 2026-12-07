

import threading
import time

def fun():
    for i in range(1, 11):
        print(f"{i} --> {threading.current_thread().name}")
        time.sleep(0.5)
class Thread1(threading.Thread):
    def run(self):
        for i in range(1, 11):
            print(f"{i} --> {threading.current_thread().name}")
            time.sleep(0.5)
t1 = threading.Thread(target = fun)     
t2 = Thread1()      

t1.start() 
t2.start()