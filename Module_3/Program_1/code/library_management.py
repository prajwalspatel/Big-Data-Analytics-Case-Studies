import json
import os
from getpass import getpass
from pathlib import Path
import certifi
from pymongo import MongoClient

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = BASE_DIR / "data" / "books.json"

uri = os.getenv("MONGODB_URI") or getpass("Enter MongoDB connection URI: ")
client = MongoClient(uri, tlsCAFile=certifi.where(), serverSelectionTimeoutMS=20000)
client.admin.command("ping")

with DATA_FILE.open(encoding="utf-8") as f:
    book_records = json.load(f)

books = client["LibraryDB"]["Books"]
books.delete_many({})
books.insert_many(book_records)

print("1. Books inserted successfully.")
print("\n2. All books:")
for book in books.find({}, {"_id": 0}):
    print(book)

books.update_one(
    {"book_id": 1},
    {"$set": {"author": "Dr. A.P.J. Abdul Kalam"}}
)
print("\n3. After updating author:")
print(books.find_one({"book_id": 1}, {"_id": 0}))

books.delete_one({"book_id": 2})
print("\n4. After deleting book 2:")
for book in books.find({}, {"_id": 0}):
    print(book)

client.close()
