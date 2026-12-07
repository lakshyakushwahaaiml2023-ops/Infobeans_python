'''Q3. Execute multiple tasks

Create three functions:
- download_file() – prints Downloading file.
- play_music() – prints Playing music.
- send_email() – prints Sending email.
Execute all three functions using separate threads.'''

import threading
import time

def download(file_size):
    while file_size:
        print(f"Downloading file...{file_size} M.B left...")
        file_size -= 1
        time.sleep(0.2)
    print("File downloaded successfully...")

def play_music(length):
    while length:
        print(f"PLaying music...{length}  left")
        length -= 1
        time.sleep(0.2)
    print("Music fininshed...")

def send_email():
    for i in range(5):
        print(f"Sending email...")
        time.sleep(0.2)
    print("Email sent...")

t1 = threading.Thread(target = download, args = [10])
t2 = threading.Thread(target = play_music, args = [12])
t3 = threading.Thread(target = send_email)

t1.start()
t2.start()
t3.start()
