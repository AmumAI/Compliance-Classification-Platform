import csv
with open("FakeDeviceSample.csv", mode="r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["Device Name"])
