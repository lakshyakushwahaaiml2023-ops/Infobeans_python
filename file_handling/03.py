'''3. Create and Write

Using w+ mode:

Create a file named notes.txt
Write 5 lines into it
Read and display all lines
'''

def write():
    try:
        with open("notes.txt","a") as f:
            f.write("Python is free ware means open source....\n")
            f.write("Python is platform independent....\n")
            f.write("Python is functional oriented programming language....\n")
            f.write("python is object oriented programming.....\n")
            f.write("Python is multiparadigm and dynamically typed programming language.....\n")
            print("Write operation executed successfullly....\n")
    except OSError as e:
        print(e)

write()