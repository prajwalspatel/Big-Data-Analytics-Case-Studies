from pathlib import Path
import csv
import json

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

with (DATA_DIR / "customers.csv").open(newline="", encoding="utf-8") as f:
    customers = list(csv.DictReader(f))

with (DATA_DIR / "transactions.json").open(encoding="utf-8") as f:
    transactions = json.load(f)

with (DATA_DIR / "reviews.txt").open(encoding="utf-8") as f:
    reviews = [line.strip() for line in f if line.strip()]

print("ONLINE SHOPPING WEBSITE DATA ANALYSIS")
print("Customer CSV records:", len(customers),
      "-> STRUCTURED (fixed rows and columns)")
print("Transaction JSON records:", len(transactions),
      "-> SEMI-STRUCTURED (key-value fields and nested objects)")
print("Product review text records:", len(reviews),
      "-> UNSTRUCTURED (free-form natural language)")

print("\nSTORAGE COMPARISON")
print("CSV: predictable columns and generally compact tabular records.")
print("JSON: flexible nested fields; field names and nesting add metadata overhead.")
print("TXT: simple variable-length text; search and analysis may need extra processing.")

print("\nEASE OF ANALYSIS")
print("CSV is generally easiest for tabular analysis because its schema is consistent.")
print("JSON is machine-readable, but nested fields may need parsing or flattening.")
print("Free-text reviews are harder to analyze with table queries and may need NLP.")
