'''14. Reverse File Content

Read file and write reversed content into another file.
'''

def rev():

    try:
        with open("Basic.txt","r") as f:
            r = f.read()
            print(r)

        with open("notes.txt","w") as f:
            f.write(r[::-1])
            print("Data successfully written in the reverse format....")
    except OSError as e:
        print(e)

rev()