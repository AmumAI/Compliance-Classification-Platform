import csv
from fastapi import FastAPI

app = FastAPI()

@app.get("/devices/{name}")
def get_device(name: str):
    with open("TriageResults.csv", newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            if row["Device Name"] == name:
                return row
    return {"error": "Device not found"}
@app.get("/health")
def health():
    return {"status": "Lets finish this"}
