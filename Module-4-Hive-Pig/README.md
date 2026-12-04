# Module 4 – Hive/Spark SQL and Pig Practicals

## Main notebook
- `Module4_Hive_Pig_Practicals.ipynb`

## Programs included
1. **Employee Salary Analysis** – creates an employee table and filters salaries above ₹50,000 using Spark SQL.
2. **Sales Data Processing** – creates sales data, filters sales above ₹10,000, stores the filtered output as CSV and reads it back.
3. **Financial Clickstream ETL** – parses web server logs, removes malformed and unsuccessful records, filters bots, masks IP addresses and stores sanitized output as Parquet.
4. **Enterprise Retail Data Warehouse** – demonstrates nested item structures, ORC storage, partitioning, bucketing and revenue analytics using Spark SQL.
5. **Pig Sales Processing** – loads a CSV-style input file using Pig Latin and filters sales above ₹10,000. A standalone version is in `02-Sales-Data-Processing-Pig/`.
6. **Pig Clickstream ETL** – parses log lines with regular expressions and filters/masks records using Pig Latin. A standalone version is in `03-Financial-Clickstream-ETL-Pig/`.

## Execution
- Open the notebook in Google Colab.
- Run the Spark SQL cells from the top.
- The Pig section installs Java 11 and Apache Pig 0.17.0, then runs the scripts with `pig -x local`.

## Accurate environment description
The supplied notebook starts Spark in `local[*]` mode and uses Spark SQL with Hive support enabled. Its employee and retail SQL examples are Spark SQL demonstrations; the notebook does not configure a separate HiveServer2 service or a remote HDFS cluster. The Pig examples explicitly use local mode. Describe these demonstrations by the execution mode shown in the notebook.
