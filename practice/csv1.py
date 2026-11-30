import csv

try:
    with open('toy.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Name', 'Age', 'City'])
        writer.writerow(['John', 30, 'New York'])
        writer.writerow(['Jane', 25, 'Los Angeles'])
        writer.writerow(['Bob', 35, 'Chicago'])

        print("Data written to toy.csv successfully...")
except OSError as e:
    print(e)