import csv
import json
import os

folder = os.path.dirname(os.path.abspath(__file__))

csv_file = os.path.join(folder, "students.csv")
json_file = os.path.join(folder, "students.json")

with open(csv_file, "r", newline="") as file:
    reader = csv.DictReader(file)
    data = list(reader)

with open(json_file, "w") as file:
    json.dump(data, file, indent=4)

print("CSV data converted to JSON successfully!")
print("JSON data written to students.json")