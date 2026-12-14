'''2. Count Characters

Using r+ mode:

Open a file
Read all contents
Print total number of characters'''

def read():
    try:
        with open("E:\Infobeans\Assignment 17 (File Handling)\Basic.txt","r+") as f:
            r = f.read()
            count = 0
            for ch in r:
                count += 1

            print(f"Total no of characters are {count}")
    except OSError as e:
        print(e)

read()