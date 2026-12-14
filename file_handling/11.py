'''11. In-place Text Editor

Using r+:

Modify only specific positions in file
Example:
Replace character at position 10'''

def modify():

    try:
        with open("fruits.txt","r+") as f:
            r = f.read()
            print("Before editing....",r)
            print()
            f.seek(15)
            f.write("X")

        with open("fruits.txt","r") as f :
            r = f.read()
            print("After Editing")
            print(r)

    except OSError as e:
        print(e)

modify()