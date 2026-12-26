import csv

INPUT_FILE = "FakeDevices25.csv"
OUTPUT_FILE = "TriageResults.csv"
MAX_CHECKIN_DAYS = 30

# 1. Read every device from the CSV
with open(INPUT_FILE, mode="r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    columns = reader.fieldnames
    devices = list(reader)

# 2. Judge each device: the first rule that matches wins
for row in devices:
    checkin_days = row["Last CheckIn Days"].strip()

    if row["Compliance Scope"].startswith("Excluded"):
        row["Compliance"] = "Excluded"
        row["Reason Non-Compliant"] = ""
    elif row["OS EOL"] == "Yes":
        row["Compliance"] = "Non-Compliant"
        row["Reason Non-Compliant"] = "OS-EOL"
    elif checkin_days == "":
        row["Compliance"] = "Non-Compliant"
        row["Reason Non-Compliant"] = "No CheckIn"
    elif int(checkin_days) > MAX_CHECKIN_DAYS:
        row["Compliance"] = "Non-Compliant"
        row["Reason Non-Compliant"] = "Last CheckIn > 30Days"
    elif row["Patch Level"] not in ["Current", "N-1"]:
        row["Compliance"] = "Non-Compliant"
        row["Reason Non-Compliant"] = "Patches missing"
    elif row["Reboot Pending"] == "Yes":
        row["Compliance"] = "At risk"
        row["Reason Non-Compliant"] = "Reboot pending"
    else:
        row["Compliance"] = "Compliant"
        row["Reason Non-Compliant"] = ""

    print(row["Device Name"], row["Compliance"], row["Reason Non-Compliant"])

# 3. Save the results to a new CSV
with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(devices)
