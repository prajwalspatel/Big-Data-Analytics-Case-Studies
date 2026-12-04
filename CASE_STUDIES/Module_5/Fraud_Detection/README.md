# Fraud Detection using Spark Structured Streaming

This supplementary case study applies a simple high-value transaction rule to a file-streaming source.

## Files
- `code/fraud_detection_stream.py`
- `data/transactions.csv`

## Run
Install PySpark, then run:
`spark-submit code/fraud_detection_stream.py`

The script copies the sample CSV into an incoming folder and reads it with Spark Structured Streaming. It flags transactions where amount > 50000.

## Scope
This is a local CSV file-streaming demonstration. It does not use Kafka, geographic velocity windows or historical user-profile joins. The original notebook did not define `input_path` before its streaming read; this standalone script provides that missing setup.
