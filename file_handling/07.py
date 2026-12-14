'''7. Copy File Content

Using file modes:

Read one file
Write contents into another file
'''

def write():
    try:
        with open("notes.txt","r") as f:
            r = f.read()
            print(r)

        with open("Basic.txt","w") as f:
            f.write(r)
            print("Write operation successfull...")

    except OSError as e:
        print(e)

write()