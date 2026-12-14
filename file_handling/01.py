'''1. Read and Modify First Word

Using r+ mode:

Create a file containing:

Hello World
Replace Hello with Hi'''

def write():
    try:
        with open("E:\Infobeans\Assignment 17 (File Handling)\Basic.txt","w") as f:
            f.write("Hello World!!!!!!!")
            print("Write operation executed successfullly....")
    except OSError as e:
        print(e)

def read():
    try:
        with open("E:\Infobeans\Assignment 17 (File Handling)\Basic.txt","r") as f:
            r = f.read()
            print(r)

    except FileNotFoundError as e:
        print(e)

    except OSError as e:
        print(e)

write()
try:
    with open("E:\Infobeans\Assignment 17 (File Handling)\Basic.txt","r+") as f:
        r = f.read()
        r = r.replace("Hello", "Hi", 1)

        f.seek(0)
        f.write(r)
        
except FileNotFoundError as e:
    print(e)

except OSError as e:
    print(e)