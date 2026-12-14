'''5. Cursor Position Practice

Using tell() and seek():

Write data to a file
Print cursor position after each operation
Move cursor to different locations'''

def write():
    try:
        with open("class.txt","w+") as f:

            print("Initial cursor position:", f.tell())
            f.write("Class is the wrapper...")

            print("After writing:", f.tell())

            f.seek(0)
            print("After seek(0):", f.tell())

            f.seek(6)
            print("After seek(6):", f.tell())
            
            print("write operation executed successfully....")
    except OSError as e:
        print(e)

write()