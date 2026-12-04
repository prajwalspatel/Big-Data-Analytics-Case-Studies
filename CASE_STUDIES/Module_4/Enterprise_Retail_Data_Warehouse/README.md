# Enterprise Retail Data Warehouse

This case study is implemented in the supplied Module 4 notebook, preserved at `NOTEBOOKS/Module_4/Module4_Hive_Pig_Practicals.ipynb`.

The notebook demonstrates:
- Nested retail transaction/item structures.
- Staging and ORC tables.
- Partitioning by transaction year and month.
- Bucketing by product category.
- Revenue analysis by product category, month and region.

The notebook was run using Spark SQL in local mode with Hive support enabled. It does not configure a separate HiveServer2 service or a remote HDFS cluster. The captured notebook output reports 8 transactions, 8 partitioned records and 8 bucketed records.
