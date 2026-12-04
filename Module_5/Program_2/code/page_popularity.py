from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import count, desc

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = BASE_DIR / "data" / "page_visits.csv"

spark = SparkSession.builder.appName("WebsitePagePopularity").getOrCreate()

try:
    df = spark.read.option("header", True).option("inferSchema", True).csv(str(INPUT_FILE))
    print("PAGE VISIT LOGS")
    df.show(truncate=False)

    print("TOP FIVE PAGES")
    df.groupBy("Page_URL").agg(
        count("*").alias("visits")
    ).orderBy(desc("visits")).limit(5).show()
finally:
    spark.stop()
