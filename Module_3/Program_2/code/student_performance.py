import os
from getpass import getpass
import certifi
from pymongo import MongoClient

uri = os.getenv("MONGODB_URI") or getpass("Enter MongoDB connection URI: ")
client = MongoClient(uri, tlsCAFile=certifi.where(), serverSelectionTimeoutMS=20000)
client.admin.command("ping")

students = client["CollegeDB"]["Student"]
students.delete_many({})

students.insert_many([
    {"name": "Arjun", "marks": 95},
    {"name": "Ananya", "marks": 92},
    {"name": "Priya", "marks": 88},
    {"name": "Rahul", "marks": 75},
    {"name": "Sneha", "marks": 68}
])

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
