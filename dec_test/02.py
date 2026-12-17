'''Q2. Give a I/P String :- Python is very Simple
    O/p :- nohtyP si yrev elpmiS'''

def reverse_word(string):
    
    words = string.split()
    for i in range(len(words)):
        words[i] = words[i][::-1]

    return " ".join(words)

string = "  Python is very Simple"
print(reverse_word(string))
