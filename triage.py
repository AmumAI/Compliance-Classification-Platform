import csv
with open("FakeDevices25.csv", mode="r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["Compliance Scope"].startswith("Excluded"):
            row["Compliance"] = "Excluded"
        elif row["OS EOL"] == "Yes":
            row["Compliance"] = "Non-Compliant"
            row["Reason Non-Compliant"] = "OS-EOL"
        elif row["Last CheckIn Days"].strip().isdigit() and int(row["Last CheckIn Days"].strip()) > 30:
            row["Compliance"] = "Non-Compliant"
            row["Reason Non-Compliant"] = "Last CheckIn > 30Days"
        else:
            row["Compliance"] = "To check"
        print(row["Device Name"], row["Compliance"], row["Reason Non-Compliant"])
