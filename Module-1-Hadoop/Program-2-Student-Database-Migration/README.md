# Program 2 – College Student Database Migration

## Aim
Create a sample student dataset, store it in MySQL and MongoDB, retrieve the records and compare insertion and retrieval processes.

## Files
- `students.csv` – common sample dataset used by both database examples
- `expected_output.txt` – expected database operations
- `../Module1_Practical_Case_Studies.ipynb` – full implementation

## Databases used
- **MySQL:** relational database with a `students` table, primary key and SQL INSERT/SELECT queries.
- **MongoDB:** document database with a `students` collection and BSON documents, inserted/upserted and retrieved using PyMongo.

## Setup
Run the Program 2 cells in the Module 1 notebook in Google Colab.

- MySQL is installed temporarily in the Colab runtime.
- MongoDB requires a MongoDB Atlas cluster, a database user, network access and a connection string. Enter the URI at the notebook's hidden prompt.
- Keep credentials private. Do not store connection strings or passwords in GitHub.

## Comparison
MySQL uses a predefined table schema and SQL. MongoDB stores flexible documents in collections and uses document queries. The practical compares operations and data models, not database speed.
