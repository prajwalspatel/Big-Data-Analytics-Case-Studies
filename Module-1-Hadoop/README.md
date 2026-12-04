# Module 1 – Big Data Analytics Practical Case Studies

This module contains the **two case studies specified for BCS714D Module 1**.

## Main notebook
- `Module1_Practical_Case_Studies.ipynb` – both programs in one notebook, in sequence.

## Program 1: Online Shopping Website Data
Classifies customer CSV files as structured data, product review text as unstructured data, and JSON transaction records as semi-structured data. It compares their storage requirements and explains the relative ease of analysis.

Sample input files:
- `Program-1-Online-Shopping/customer_details.csv`
- `Program-1-Online-Shopping/product_reviews.txt`
- `Program-1-Online-Shopping/transaction_records.json`

## Program 2: College Student Database Migration
Creates a common student dataset, stores it in MySQL and MongoDB, retrieves the records and compares insertion and retrieval.

Sample input file:
- `Program-2-Student-Database-Migration/students.csv`

## How to run
1. Open the notebook in Google Colab.
2. Run cells from top to bottom.
3. Program 1 creates and reads the example files in the runtime.
4. Program 2 installs a temporary MySQL server in the Colab runtime. MongoDB operations require a MongoDB Atlas cluster and a connection string entered at the hidden prompt.

## Security and scope
- All sample records are synthetic.
- Never paste database credentials into code cells or commit them to GitHub.
- The MySQL service is temporary to the Colab runtime.
- The MongoDB connection string is requested interactively and is not saved in the notebook.
- This practical compares database workflows using a small sample; it is not a performance benchmark.
