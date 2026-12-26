import csv
with open("FakeDevices25.csv", mode="r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["Device Name"])
