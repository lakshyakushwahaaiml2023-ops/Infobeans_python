'''9. Mini Notepad

Create menu:

1. Write File
2. Append File
3. Read File
4. Exit

Use proper file modes for each option.'''

def write(data):
    try:
        with open("Mini Notepad.txt","w") as f:
            f.write(data)
            print("Write operation successfully executed.....")
    except OSError as e:
        print(e)

def read():
    try:
        with open("Mini Notepad.txt","r") as f:
            r = f.read()
            print(r)
    except OSError as e:
        print(e)

def append(data):
    try:
        with open("Mini Notepad.txt","a") as f:
            f.write(data)
            print("Append operation successfully executed.....")
    except OSError as e:
        print(e)

write("Hello Cheeku...")
read()
append("Hello Peeku...")
read()