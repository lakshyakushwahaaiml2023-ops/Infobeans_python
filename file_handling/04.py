'''4. Append User Input

Using a+ mode:

Ask user for a sentence
Append it to a file
Display complete file content'''

def read():
    try:
        with open("notes.txt","r") as f:
            r = f.read()
            print(r)
    except OSError as e:
        print(e)

def write():
    try:
        with open("notes.txt","a+") as f:
            user = input("Type something intresting about python : ")
            user = user + "\n"
            f.write(user)
            print("Write ")
    except OSError as e:
        print(e)

write()
read()