# Big Data Analytics Laboratory – BDA Assignment

## Student Details
- **Course:** B.E. Computer Science and Engineering
- **Subject:** Big Data Analytics (BDA)
- **Academic Year:** 2026–2027

## About the Repository
This repository contains the Big Data Analytics laboratory programs and supplementary case studies. The main module layout follows the structure shown in the instructor's reference repository.

## Modules and Programs

### Module 1 – Data Processing and Classification
- Program 1: Online Shopping Website Data Classification.
- Program 2: College Student Database Migration from MySQL to MongoDB.

**Technologies:** Python, MySQL, MongoDB.

### Module 2 – Hadoop and HDFS
- Program 1: University Assignment Storage using HDFS.
- Program 2: Social Media Hashtag Count using MapReduce.

**Technologies:** Hadoop, HDFS, Java, Python, MapReduce, Hadoop Streaming.

### Module 3 – NoSQL Database and Data Analysis
- Program 1: Library Management System using MongoDB CRUD Operations.
- Program 2: Student Performance Analysis using MongoDB.

**Technologies:** MongoDB, Python, PyMongo.

### Module 4 – Hive and Pig
- Program 1: Employee Salary Analysis using Hive.
- Program 2: Sales Data Processing using Apache Pig.

**Technologies:** Hadoop, Hive, HiveQL, Apache Pig.

### Module 5 – Apache Spark and PySpark
- Program 1: Movie Sentiment Analysis using PySpark.
- Program 2: Page Popularity Analysis using PySpark.

**Technologies:** Apache Spark, PySpark, Python.

## Repository Structure

```text
BDA_ASSIGNMENT/
├── Module_1/
│   ├── Program_1/
│   │   ├── code/
│   │   ├── data/
│   │   ├── output/
│   │   └── README.txt
│   └── Program_2/
├── Module_2/
├── Module_3/
├── Module_4/
├── Module_5/
├── CASE_STUDIES/
├── NOTEBOOKS/
└── README.md
```

Each program contains its source code, input data, output or execution notes, and a README with setup and run instructions.

## Supplementary Case Studies
Additional work is kept separately under `CASE_STUDIES/` so the two required programs in each module remain easy to locate:
- Module 2: Telecom Call Detail Record (CDR) dropped-call analysis using Hadoop Streaming.
- Module 3: additional MongoDB programs (e-commerce catalog, IoT telemetry and multi-document transactions).
- Module 4: financial clickstream ETL and enterprise retail data warehouse.
- Module 5: streaming fraud detection and an intelligent search engine using PageRank.

See each module subfolder for scope and notebook references.

## Execution Notes
- HDFS operations require Hadoop to be configured and running. The supplied Module 2 notebook also demonstrates a clearly labelled local-folder simulation when HDFS is unavailable.
- The Module 2 hashtag program includes a local Python demonstration, a Hadoop Java MapReduce source file and Hadoop Streaming mapper/reducer scripts. The Java job must be compiled with the Hadoop classpath before running.
- Module 3 MongoDB programs require MongoDB access. Connection strings are requested securely or read from environment variables; do not commit credentials.
- Module 4 Program 1 includes a HiveQL script matching the instructor's reference format. The supplied notebook's employee query was demonstrated using Spark SQL with Hive support enabled, not through a separate HiveServer2 service.
- Module 4 Program 2 uses Apache Pig local mode in the supplied notebook.
- Module 5 programs use PySpark. The two required programs are kept separate from the additional streaming and PageRank case studies.

## Original Notebooks
The original supplied notebooks for Modules 1–5 are preserved in `NOTEBOOKS/`. They provide the full practical workflow and retain supplementary work beyond the two main programs.
