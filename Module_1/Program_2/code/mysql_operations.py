import csv
import os
from pathlib import Path
import mysql.connector

BASE_DIR = Path(__file__).resolve().parents[1]
CSV_FILE = BASE_DIR / "data" / "students.csv"

connection = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST", "localhost"),
    user=os.getenv("MYSQL_USER", "root"),
    password=os.getenv("MYSQL_PASSWORD", "")
)
cursor = connection.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS college_migration_demo")
cursor.execute("USE college_migration_demo")
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    usn VARCHAR(20) PRIMARY KEY,
    name VARCHAR(80) NOT NULL,
    branch VARCHAR(20) NOT NULL,
    semester INT NOT NULL,
    marks DECIMAL(5,2) NOT NULL,
    city VARCHAR(60)
)
""")

with CSV_FILE.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

sql = """
INSERT INTO students (usn, name, branch, semester, marks, city)
VALUES (%(usn)s, %(name)s, %(branch)s, %(semester)s, %(marks)s, %(city)s)
ON DUPLICATE KEY UPDATE
    name=VALUES(name), branch=VALUES(branch), semester=VALUES(semester),
    marks=VALUES(marks), city=VALUES(city)
"""
cursor.executemany(sql, rows)
connection.commit()
print("MySQL records inserted/updated:", cursor.rowcount)

cursor.execute("""
SELECT usn, name, branch, semester, marks, city
FROM students ORDER BY usn
""")
print("\nSTUDENT RECORDS FROM MYSQL")
for row in cursor.fetchall():
    print(row)

cursor.execute("SELECT usn, name, marks FROM students WHERE marks > 80 ORDER BY marks DESC")
print("\nSTUDENTS SCORING ABOVE 80")
for row in cursor.fetchall():
    print(row)

cursor.close()
connection.close()
