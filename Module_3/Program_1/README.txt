Program 1: Library Management System using MongoDB CRUD Operations

Aim:
Insert book documents, display all books, update a selected author and delete a selected book.

Install:
python3 -m pip install pymongo certifi

Set MONGODB_URI to a MongoDB Atlas URI, or enter the URI at the hidden prompt.
Run:
python3 code/library_management.py

The script uses database LibraryDB and collection Books. It clears only that sample collection before inserting the example records; do not point it at a real library database.
