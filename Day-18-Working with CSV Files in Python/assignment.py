from pathlib import Path
import csv

script_folder = Path(__file__).parent
file_locator = script_folder / 'expenses.csv'

with open(file_locator, "r", newline='') as file:
    reader = csv.DictReader(file)
    print(reader)
    record = []

    for row in reader:
        print(row["item"])
        record.append(row)

    for i in record:
        i["amount"] = int(i["amount"])

    expense = 0
    counter = 0
    for a in record:
        expense = expense + a["amount"]
        counter += 1

    print(expense)
    print(counter)
