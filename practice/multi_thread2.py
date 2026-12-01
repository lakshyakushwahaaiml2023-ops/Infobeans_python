import threading
import time

def test():
    for i in range(5):
        print(f"Hello...{threading.current_thread().name}")
        time.sleep(0.5)

t1 = threading.Thread(target = test)
t2 = threading.Thread(target = test)
t1.start()
t2.start()