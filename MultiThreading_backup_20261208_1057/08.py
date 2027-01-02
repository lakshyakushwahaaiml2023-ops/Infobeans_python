""""Q8. Sleep and execution

Create three threads that print their names five times.

Use time.sleep() with different delays and observe
 the execution order."""
 
import time
import threading 
 
class Thread1(threading.Thread):
    def __init__(self, delay):
        super().__init__()
        self.delay = delay
        
    def run(self):
        for i in range(10):
            print(f"{i} --> {threading.current_thread().name}")
            time.sleep(self.delay)
t1 = Thread1(delay = 0.5)   
t2 = Thread1(delay = 0.9) 
t3 = Thread1(delay = 1.5)
 
t1.start()
t2.start()
t3.start()