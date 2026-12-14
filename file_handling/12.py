'''12. File Merge Program

Merge contents of 3 files into one file.'''

def merge():
    try:
        with open("basic.txt","r") as f:
            d1 = f.read()
            print("Data retrievd from file one....")

        with open("fruits.txt","r") as f:
            d2 = f.read()
            print("Data retrievd from file two...")

        with open("mini notepad.txt","r") as f:
            d3 = f.read()
            print("Data retrived from file three...")

        with open("merge.txt","w") as f:
            mer = d1+d2+d3
            f.write(mer)
            print("Merged successfully...")

    except OSError as e :
        print(e)

merge()