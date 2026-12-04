# Big Data Analytics – Case Studies

This public repository contains practical notebooks, sample input data, outputs and execution guides for the **Big Data Analytics (BCS714D)** course.

## Modules

| Module | Area | Main contents |
|---|---|---|
| 1 | Big Data Analytics case studies | Online shopping data classification; MySQL-to-MongoDB student database migration |
| 2 | Hadoop HDFS and MapReduce | University file storage operations and social-media hashtag analysis |
| 3 | MongoDB | Library CRUD, student analysis, e-commerce catalog, IoT telemetry and ACID transactions |
| 4 | Hive/Spark SQL and Pig | Employee salary, sales processing, clickstream ETL, retail warehouse and Pig examples |
| 5 | Apache Spark | Movie review analysis, page popularity, structured streaming fraud filter and PageRank search |

## Repository structure

- `Module-1-Hadoop/` – Module 1 case-study notebook and input data.
- `Module-2-MapReduce/` – supplied Module 2 notebook and guide.
- `Module-3-MongoDB/` – supplied MongoDB notebook and guide.
- `Module-4-Hive-Pig/` – supplied Spark SQL/Pig notebook, Pig scripts, sample inputs and outputs.
- `Module-5-Apache-Spark/` – supplied Spark notebook, transaction input CSV and guide.

## How to use
1. Open a module folder.
2. Read its `README.md` for requirements and run instructions.
3. Open the `.ipynb` file in Google Colab or Jupyter and run the cells in order.
4. Use the supplied input files where instructed.

## Execution and scope notes
- Module 1 contains two repository-created case studies with synthetic sample datasets. MySQL is installed temporarily in the Colab runtime; MongoDB requires a separately configured Atlas cluster.
- The Module 2 HDFS notebook falls back to a local-folder simulation when the Hadoop command is unavailable. Its MapReduce demonstration runs in standalone Python mode by default.
- The Module 4 notebook uses Spark in local mode with Spark SQL/Hive support enabled; it does not set up a separate HiveServer2 service or remote HDFS cluster. Its Pig commands use local mode.
- The Module 5 streaming example uses a CSV file source and an amount threshold; it is not a Kafka-based deployment.
- Do not commit passwords, API keys, access tokens or other credentials. MongoDB Atlas credentials are requested interactively.
