'''13. Log System

Using a+:

Maintain log entries with timestamps.

Example:

[10:30] User Login'''

from datetime import datetime

def log():
    try:
        with open("log.txt", 'a+') as f:
            name = input("Enter name: ")
            log_data = name + " | " + str(datetime.now())
            f.write(log_data + "\n")
            print("Log data written successfully...")
    except OSError as e:
        print(e)

log()