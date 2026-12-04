# Financial Clickstream ETL Pipeline

This supplementary case study reads banking website logs, extracts fields, filters invalid and unsuccessful records, removes bot traffic and masks IP addresses.

## Files
- `code/clickstream.pig` – Pig Latin implementation from the supplied notebook.
- `data/banking_logs.txt` – sample server log lines.
- `output/output.txt` – captured local Pig output.
- The Spark-based ETL workflow is also preserved in the Module 4 notebook under `NOTEBOOKS/Module_4/`.

## Run the Pig version
From this folder, with Java 11 and Apache Pig installed:
`pig -x local code/clickstream.pig`

The script currently reads `data/banking_logs.txt`; the path in the LOAD statement should be run from this folder.
