Program 2: College Student Database Migration

Aim:
Create a sample student dataset, store it in MySQL and MongoDB, retrieve the records and compare insertion and retrieval.

Files:
- code/mysql_operations.py
- code/mongodb_operations.py
- data/students.csv
- output/README.txt

Install Python connectors:
python3 -m pip install mysql-connector-python pymongo certifi

MySQL:
Ensure the MySQL server is running and set MYSQL_USER / MYSQL_PASSWORD environment variables if needed.
Run: python3 code/mysql_operations.py

MongoDB:
Set MONGODB_URI to your MongoDB connection string, or enter it at the hidden prompt.
Run: python3 code/mongodb_operations.py

Do not write passwords or MongoDB URIs in source code or commit them to GitHub.
