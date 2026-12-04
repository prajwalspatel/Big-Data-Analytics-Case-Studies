from pathlib import Path
import shutil

from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from pyspark.sql.types import (
    StructType, StructField, IntegerType, StringType,
    DoubleType, TimestampType
)

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = BASE_DIR / "data" / "transactions.csv"
INPUT_DIR = BASE_DIR / "data" / "incoming"

INPUT_DIR.mkdir(parents=True, exist_ok=True)
for old_file in INPUT_DIR.glob("*.csv"):
    old_file.unlink()
shutil.copy2(DATA_FILE, INPUT_DIR / "transactions.csv")

schema = StructType([
    StructField("transaction_id", IntegerType(), True),
    StructField("card_id", StringType(), True),
    StructField("amount", DoubleType(), True),
    StructField("city", StringType(), True),
    StructField("timestamp", TimestampType(), True)
])

spark = SparkSession.builder.appName("FraudDetection").getOrCreate()
try:
    stream_df = (
        spark.readStream
        .schema(schema)
        .option("header", "true")
        .option("maxFilesPerTrigger", 1)
        .csv(str(INPUT_DIR))
    )

    fraud_df = stream_df.filter(col("amount") > 50000)
    query = (
        fraud_df.writeStream
        .format("console")
        .outputMode("append")
        .option("truncate", False)
        .start()
    )
    query.processAllAvailable()
    query.stop()
finally:
    spark.stop()
