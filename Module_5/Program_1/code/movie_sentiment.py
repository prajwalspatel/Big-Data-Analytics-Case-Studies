from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = BASE_DIR / "data" / "movie_reviews.csv"

spark = SparkSession.builder.appName("MovieReviewAnalysis").getOrCreate()

try:
    df = spark.read.option("header", True).option("inferSchema", True).csv(str(INPUT_FILE))
    print("ALL MOVIE REVIEWS")
    df.show(truncate=False)

    print("COUNTS BY SENTIMENT")
    df.groupBy("Sentiment").agg(
        count("*").alias("Total_Reviews")
    ).orderBy("Sentiment").show()

    positive = df.filter(col("Sentiment") == "Positive").count()
    negative = df.filter(col("Sentiment") == "Negative").count()
    print("Positive Reviews:", positive)
    print("Negative Reviews:", negative)
finally:
    spark.stop()
