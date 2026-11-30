import csv
try:
    with open('toy.csv', 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)
except OSError as e:
    print(e)