import csv
import os
from getpass import getpass
from pathlib import Path
import certifi
from pymongo import MongoClient

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = BASE_DIR / "data" / "students.csv"

uri = os.getenv("MONGODB_URI") or getpass("Enter MongoDB connection URI: ")
client = MongoClient(uri, tlsCAFile=certifi.where(), serverSelectionTimeoutMS=20000)
client.admin.command("ping")

with DATA_FILE.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

student_records = [
    {"name": row["name"], "marks": int(row["marks"])}
    for row in rows
]

students = client["CollegeDB"]["Student"]
students.delete_many({})
students.insert_many(student_records)

print("1. Student records inserted successfully.")
print("\n2. All student records:")
for student in students.find({}, {"_id": 0}):
    print(student)

print("\n3. Students scoring more than 80 marks:")
for student in students.find(
    {"marks": {"$gt": 80}}, {"_id": 0}
).sort("marks", -1):
    print(student)

count = students.count_documents({"marks": {"$gt": 80}})
print("\n4. Number of students scoring above 80:", count)

client.close()
