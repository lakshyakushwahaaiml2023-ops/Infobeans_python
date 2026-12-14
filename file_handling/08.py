'''8. Line Number Writer

Using a+ mode:

Append lines like:

1. Apple
2. Mango
3. Banana

Automatically maintain numbering.'''

fruits = ["Apple", "Mango", "Banana"]

def write():
    count = 1
    with open("fruits.txt","w+") as f:
        for i in fruits:
            f.write(f"{count}. {i}\n")
            count += 1
        print("Write operation successfull...")

write()