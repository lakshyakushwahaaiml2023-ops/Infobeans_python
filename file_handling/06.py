'''6. Replace Specific Word

Using r+ mode:

Replace every occurrence of:

Python

with:

Java'''

def read():
    try:
        with open("notes.txt", "r") as f:
            r = f.read()
            print(r)
    except OSError as e:
        print(e)

def write():
    try:
        with open("notes.txt", "r+") as f:
            data = f.read()
            data = data.replace("Python", "Java")
            f.seek(0)
            f.write(data)
            print("Write operation successfull...")

    except OSError as e:
        print(e)


write()