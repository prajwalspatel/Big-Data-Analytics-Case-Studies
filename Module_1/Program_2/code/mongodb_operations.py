import csv
import os
from getpass import getpass
from pathlib import Path
import certifi
from pymongo import MongoClient, UpdateOne

BASE_DIR = Path(__file__).resolve().parents[1]
CSV_FILE = BASE_DIR / "data" / "students.csv"

uri = os.getenv("MONGODB_URI") or getpass("Enter MongoDB connection URI: ")
client = MongoClient(uri, tlsCAFile=certifi.where(), serverSelectionTimeoutMS=20000)
client.admin.command("ping")

collection = client["college_migration_demo"]["students"]

with CSV_FILE.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

documents = [
    {
        "usn": row["usn"],
        "name": row["name"],
        "branch": row["branch"],
        "semester": int(row["semester"]),
        "marks": float(row["marks"]),
        "city": row["city"]
    }
    for row in rows
]

operations = [
    UpdateOne({"usn": doc["usn"]}, {"$set": doc}, upsert=True)
    for doc in documents
]
result = collection.bulk_write(operations)
print("MongoDB inserted:", len(result.upserted_ids),
      "updated:", result.modified_count)

print("\nSTUDENT DOCUMENTS FROM MONGODB")
for doc in collection.find({}, {"_id": 0}).sort("usn", 1):
    print(doc)

print("\nSTUDENTS SCORING ABOVE 80")
for doc in collection.find({"marks": {"$gt": 80}}, {"_id": 0}).sort("marks", -1):
    print(doc)

client.close()
