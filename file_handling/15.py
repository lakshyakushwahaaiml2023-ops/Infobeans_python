'''15. Word Frequency Counter

Count frequency of each word in a text file.

Example:

Python -> 5
Java -> 2'''

res = {}
def count():
    try:
        with open("notes.txt","r") as f:
            r = f.read()
            r = r.split()
            for i in r:
                if i in res:
                    res[i] += 1
                else:
                    res[i] = 1
        print(f"Frequency of each word in the text file {res}")
    except OSError as e:
        print(e)
        
count()