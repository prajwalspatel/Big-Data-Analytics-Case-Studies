import os
from getpass import getpass
import certifi
from pymongo import MongoClient

uri = os.getenv("MONGODB_URI") or getpass("Enter MongoDB connection URI: ")
client = MongoClient(uri, tlsCAFile=certifi.where(), serverSelectionTimeoutMS=20000)
client.admin.command("ping")

books = client["LibraryDB"]["Books"]
books.delete_many({})

books.insert_many([
    {"book_id": 1, "title": "Wings of Fire", "author": "A.P.J. Abdul Kalam", "price": 250},
    {"book_id": 2, "title": "The Alchemist", "author": "Paulo Coelho", "price": 300},
    {"book_id": 3, "title": "India After Gandhi", "author": "Ramachandra Guha", "price": 450}
])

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
